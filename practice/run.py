"""JNU ChatGPT/Codex practice; original data and reference results are read-only."""
import argparse
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, confusion_matrix, precision_recall_curve, roc_auc_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw"
CLEAN = ROOT / "data/clean/practice_dataset.csv"
DEMO = ROOT / "practice/data"
OUT = ROOT / "work_outputs"
REFERENCE = ROOT / "results"

TARGET = "disease_next_3d"

FEATURE_SETS = {
    "M0_baseline": [
        "age_days", "weight_kg", "ambient_temp_c", "humidity_pct", "pen_id",
    ],
    "M1_current_vitality": [
        "age_days", "weight_kg", "ambient_temp_c", "humidity_pct", "pen_id",
        "activity_minutes", "distance_m", "lying_ratio", "feeding_visits",
        "feeding_minutes", "drinking_visits", "social_contacts",
        "posture_changes", "cough_events", "vitality_score",
        "camera_coverage_pct",
    ],
    "M2_change": [
        "age_days", "weight_kg", "ambient_temp_c", "humidity_pct", "pen_id",
        "activity_minutes", "distance_m", "lying_ratio", "feeding_visits",
        "feeding_minutes", "drinking_visits", "social_contacts",
        "posture_changes", "cough_events", "vitality_score",
        "camera_coverage_pct",
        "vitality_delta_3d", "activity_delta_pct_3d", "cough_events_prior_3d",
    ],
}


def build_model(features):
    categorical = [c for c in features if c in {"pen_id", "sex", "breed"}]
    numeric = [c for c in features if c not in categorical]
    prep = ColumnTransformer([
        (
            "num",
            Pipeline([
                ("impute", SimpleImputer(strategy="median")),
                ("scale", StandardScaler()),
            ]),
            numeric,
        ),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
    ])
    return Pipeline([
        ("prep", prep),
        ("model", LogisticRegression(max_iter=2000, class_weight="balanced")),
    ])


def choose_threshold(y_true, probabilities, min_sensitivity=0.80):
    """validation에서 민감도 ≥ 0.80을 만족하는 임계값 중 정밀도 최대."""
    precision, recall, thresholds = precision_recall_curve(y_true, probabilities)
    # precision/recall length = len(thresholds)+1; align to thresholds
    precision, recall = precision[:-1], recall[:-1]
    if len(thresholds) == 0:
        return 0.5
    eligible = recall >= min_sensitivity
    if not np.any(eligible):
        # 목표 민감도를 못 맞추면 민감도 최대 지점
        return float(thresholds[int(np.argmax(recall))])
    idx = np.where(eligible)[0]
    best_local = idx[int(np.argmax(precision[eligible]))]
    return float(thresholds[best_local])


def compute_metrics(y_true, probabilities, threshold):
    pred = probabilities >= threshold
    tn, fp, fn, tp = confusion_matrix(y_true, pred, labels=[0, 1]).ravel()
    return {
        "n": int(len(y_true)),
        "positives": int(np.sum(y_true)),
        "auprc": float(average_precision_score(y_true, probabilities)),
        "auroc": float(roc_auc_score(y_true, probabilities)),
        "threshold": float(threshold),
        "sensitivity": float(tp / (tp + fn) if tp + fn else 0),
        "specificity": float(tn / (tn + fp) if tn + fp else 0),
        "ppv": float(tp / (tp + fp) if tp + fp else 0),
        "alerts_per_100_pig_days": float(100 * (tp + fp) / len(y_true)),
        "tp": int(tp),
        "fp": int(fp),
        "fn": int(fn),
        "tn": int(tn),
    }

def load():
    return pd.read_csv(CLEAN, parse_dates=["observation_date"])

def output(day):
    p = OUT / ("day%02d" % day)
    p.mkdir(parents=True, exist_ok=True)
    return p

def save_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False), encoding="utf-8")

def model_input(p):
    needed = sorted(set().union(*FEATURE_SETS.values()))
    return p.dropna(subset=needed + [TARGET]).copy()

def split_summary(p):
    m = model_input(p)
    rows = []
    for split in ["train", "validation", "test"]:
        c = p[p.split.eq(split)]
        a = m[m.split.eq(split)]
        rows.append(dict(split=split,clean_rows=len(c),clean_positives=int(c[TARGET].sum()),model_rows=len(a),model_positives=int(a[TARGET].sum())))
    return pd.DataFrame(rows)

def day1():
    d=output(1)
    p=load()
    save_json(d/"dataset_summary.json", json.loads((ROOT/"dataset_summary.json").read_text(encoding="utf-8")))
    # No model performance or test outcomes before the analysis plan is fixed.
    pd.DataFrame({"column":p.columns,"dtype":[str(p[c].dtype) for c in p.columns]}).to_csv(d/"data_schema.csv",index=False)
    print("Day 1: dataset_summary.json, data_schema.csv; write the research plan before inspecting performance.")

def day2():
    d=output(2)
    observations=pd.read_csv(RAW/"pig_daily_observations.csv",parse_dates=["observation_date"])
    metadata=pd.read_csv(RAW/"pig_metadata.csv")
    events=pd.read_csv(RAW/"disease_events.csv",parse_dates=["clinical_onset_date"])
    p=load()
    # Original notebook QC order and core columns.
    # 제외 기준을 단계적으로 적용해 건수를 기록 (원자료는 수정하지 않음)
    df = observations.copy()
    exclusion_log = []

    def log_exclude(name, before, after):
        exclusion_log.append({"step": name, "before": before, "removed": before - after, "after": after})

    before = len(df)
    df = df.drop_duplicates(["pig_id", "observation_date"], keep="first")
    log_exclude("drop_duplicate_pig_days", before, len(df))

    before = len(df)
    df = df.loc[df["valid"].astype(bool)].copy()
    log_exclude("valid_True_only", before, len(df))

    before = len(df)
    df = df.loc[df["camera_coverage_pct"] >= 70].copy()
    log_exclude("coverage_ge_70", before, len(df))

    before = len(df)
    ok_distance = df["distance_m"].isna() | (df["distance_m"] >= 0)
    ok_lying = df["lying_ratio"].isna() | df["lying_ratio"].between(0, 1)
    ok_cov = df["camera_coverage_pct"].between(0, 100)
    df = df.loc[ok_distance & ok_lying & ok_cov].copy()
    log_exclude("range_checks", before, len(df))

    core_cols = [
        "activity_minutes", "distance_m", "lying_ratio",
        "feeding_minutes", "vitality_score", "ambient_temp_c", "humidity_pct",
    ]
    before = len(df)
    df = df.dropna(subset=core_cols).copy()
    log_exclude("drop_core_missing", before, len(df))

    exclusion_table = pd.DataFrame(exclusion_log)
    exclusion_table.to_csv(d/"qc_log.csv",index=False)
    df.to_csv(d/"qc_observations.csv",index=False)
    observations.isna().sum().rename("missing").to_csv(d/"raw_missing.csv")
    merged=observations.merge(metadata[["pig_id","pen_id"]],on="pig_id",how="left",validate="many_to_one",indicator=True,suffixes=("","_metadata"))
    missing_ids=int(merged["_merge"].ne("both").sum())
    if missing_ids or not merged.pen_id.eq(merged.pen_id_metadata).all():
        raise ValueError("metadata join mismatch")
    # Recompute the label from confirmed onset dates on the provided clean rows.
    keyed=p[["pig_id","observation_date",TARGET]].reset_index(drop=True).reset_index(names="row_id")
    joined=keyed.merge(events[["pig_id","clinical_onset_date"]],on="pig_id",how="left")
    delta=(joined.clinical_onset_date-joined.observation_date).dt.days
    positive=set(joined.loc[delta.between(1,3),"row_id"])
    computed=keyed.row_id.isin(positive).astype(int)
    label_mismatch=int(computed.ne(keyed[TARGET]).sum())
    if label_mismatch: raise ValueError("clean label mismatch")
    m=model_input(p)
    m.to_csv(d/"analysis_input.csv",index=False)
    split_summary(p).to_csv(d/"split_summary.csv",index=False)
    save_json(d/"label_check.json",{"raw_rows":len(observations),"metadata_rows":len(metadata),"event_rows":len(events),"metadata_unmatched_rows":missing_ids,"label_mismatch":label_mismatch,"qc_candidate_rows":len(df),"provided_clean_rows":len(p),"common_model_rows":len(m)})
    s=pd.read_csv(DEMO/"survey_demo.csv").filter(regex="^item_")
    k=s.shape[1]
    alpha=float(k/(k-1)*(1-s.var(ddof=1).sum()/s.sum(axis=1).var(ddof=1)))
    save_json(d/"survey_reliability.json",{"synthetic":True,"n":len(s),"items":k,"cronbach_alpha":alpha})
    print(exclusion_table.to_string(index=False))
    print(split_summary(p).to_string(index=False))

def group_summary(p):
    rows=[]
    for label,g in p.groupby(TARGET):
        rows.append({TARGET:int(label),"rows":len(g),"vitality_score_n":int(g.vitality_score.count()),"vitality_score_mean":g.vitality_score.mean(),"vitality_delta_3d_n":int(g.vitality_delta_3d.count()),"vitality_delta_3d_mean":g.vitality_delta_3d.mean(),"activity_minutes_mean":g.activity_minutes.mean(),"cough_events_mean":g.cough_events.mean()})
    return pd.DataFrame(rows)

def demo_stats():
    demo=pd.read_csv(DEMO/"stats_demo.csv")
    a=demo[demo.group.eq("A")].after
    b=demo[demo.group.eq("B")].after
    c=demo[demo.group.eq("C")].after
    diff=demo.after-demo.before
    t=stats.ttest_ind(a,b,equal_var=False)
    paired=stats.ttest_rel(demo.after,demo.before)
    f=stats.f_oneway(a,b,c)
    tab=pd.crosstab(demo.group,demo.success)
    chi=stats.chi2_contingency(tab,correction=False)
    pooled=np.sqrt(((len(a)-1)*a.var(ddof=1)+(len(b)-1)*b.var(ddof=1))/(len(a)+len(b)-2))
    ci=stats.t.interval(.95,df=len(diff)-1,loc=float(diff.mean()),scale=stats.sem(diff))
    return {"synthetic":True,"welch_t":{"statistic":float(t.statistic),"p":float(t.pvalue),"cohens_d_A_minus_B":float((a.mean()-b.mean())/pooled)},"paired_t":{"statistic":float(paired.statistic),"p":float(paired.pvalue),"mean_difference":float(diff.mean()),"ci95":[float(x) for x in ci]},"anova":{"statistic":float(f.statistic),"p":float(f.pvalue)},"chi_square_demo":{"statistic":float(chi.statistic),"p":float(chi.pvalue),"min_expected":float(chi.expected_freq.min()),"warning":"Small expected counts; demonstration only, consider exact/permutation methods."}}

def day3():
    d=output(3)
    p=load()
    group_summary(p).to_csv(d/"group_summary.csv",index=False)
    split_summary(p).to_csv(d/"split_summary.csv",index=False)
    save_json(d/"stats_demo_results.json",demo_stats())
    save_json(d/"exploratory_correlation.json",{"pearson_temp_vitality":float(p.ambient_temp_c.corr(p.vitality_score)),"interpretation":"Descriptive; repeated pig-days are not independent."})
    m=model_input(p)
    train=m[m.split.eq("train")]
    val=m[m.split.eq("validation")]
    test=m[m.split.eq("test")]
    all_results={}
    pred=test[["observation_date","pig_id","pen_id",TARGET]].copy()
    coef=[]
    for name, features in FEATURE_SETS.items():
        model=build_model(features)
        model.fit(train[features],train[TARGET])
        v=model.predict_proba(val[features])[:,1]
        threshold=choose_threshold(val[TARGET].to_numpy(),v)
        t=model.predict_proba(test[features])[:,1]
        all_results[name]=compute_metrics(test[TARGET].to_numpy(),t,threshold)
        pred["prob_"+name]=t
        for f,c in zip(model.named_steps["prep"].get_feature_names_out(),model.named_steps["model"].coef_[0]):
            coef.append({"model":name,"feature":f,"coefficient":float(c)})
    result=pd.DataFrame(all_results).T.reset_index(names="model")
    result.to_csv(d/"model_comparison.csv",index=False)
    pred.to_csv(d/"test_predictions.csv",index=False)
    pd.DataFrame(coef).to_csv(d/"model_coefficients.csv",index=False)
    save_json(d/"metrics.json",all_results)
    print(result.round(4).to_string(index=False))
    print("Reference protocol, not independent external validation; discuss temporal embargo and repeated subjects.")

def day4(source):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    d=output(4)
    p=load()
    e=pd.read_csv(RAW/"disease_events.csv",parse_dates=["clinical_onset_date"])
    fig,axes=plt.subplots(1,2,figsize=(10,4),layout="constrained")
    v=[p.loc[p[TARGET].eq(i),"vitality_delta_3d"].dropna() for i in [0,1]]
    axes[0].boxplot(v)
    axes[0].set_xticks([1,2],["Negative (n=%d)"%len(v[0]),"Positive (n=%d)"%len(v[1])])
    axes[0].set(ylabel="Vitality change (points)",title="A. Prior-baseline change")
    axes[0].axhline(0,color="gray",ls="--")
    axes[1].scatter(p.ambient_temp_c,p.vitality_score,s=6,alpha=.22)
    axes[1].set(xlabel="Temperature (C)",ylabel="Vitality score (0-100)",title="B. Environment and vitality")
    def export(fig,name):
        for ext in ["png","pdf","svg"]:
            fig.savefig(d/(name+"."+ext),dpi=300,bbox_inches="tight")
        plt.close(fig)
    export(fig,"fig01_eda")
    traj=p.merge(e[["event_id","pig_id","clinical_onset_date"]],on="pig_id",how="inner")
    traj["days_before"]=(traj.clinical_onset_date-traj.observation_date).dt.days
    traj=traj[traj.days_before.between(1,7)]
    daily=traj.groupby("days_before").agg(n=("event_id","size"),vitality_score=("vitality_score","mean"),vitality_delta_3d=("vitality_delta_3d","mean"),activity_minutes=("activity_minutes","mean")).sort_index(ascending=False)
    daily.to_csv(d/"trajectory.csv")
    fig,ax=plt.subplots(figsize=(7,4),layout="constrained")
    ax.plot(-daily.index,daily.vitality_score,marker="o",label="Vitality score")
    ax.plot(-daily.index,daily.vitality_delta_3d,marker="s",label="Change from baseline")
    ax.set(xlabel="Day relative to onset",ylabel="Mean score / points",title="Pre-onset trajectory")
    ax.set_xticks(-daily.index,[f"-{i} (n={n})" for i,n in zip(daily.index,daily.n)],rotation=30)
    ax.legend()
    export(fig,"fig02_trajectory")
    if source=="fresh":
        predfile=output(3)/"test_predictions.csv"
        metricfile=output(3)/"model_comparison.csv"
        if not predfile.exists() or not metricfile.exists():
            raise FileNotFoundError("Run day 3 first, or use --figure-source reference")
    else:
        predfile=REFERENCE/"thesis_test_predictions.csv"
        metricfile=REFERENCE/"thesis_model_comparison.csv"
    pred=pd.read_csv(predfile)
    metric=pd.read_csv(metricfile)
    assert len(pred)==666 and int(pred[TARGET].sum())==25
    fig,ax=plt.subplots(figsize=(6,5),layout="constrained")
    for name in FEATURE_SETS:
        prec,rec,_=precision_recall_curve(pred[TARGET],pred["prob_"+name])
        ap=average_precision_score(pred[TARGET],pred["prob_"+name])
        ax.plot(rec,prec,label=f"{name} (AP={ap:.3f})")
    ax.axhline(pred[TARGET].mean(),color="gray",ls="--",label="Positive fraction")
    ax.set(xlabel="Recall",ylabel="Precision",title="Precision-recall (test)",xlim=(0,1),ylim=(0,1.03))
    ax.legend(fontsize=8)
    export(fig,"fig03_pr_curve")
    metric.to_csv(d/"model_comparison.csv",index=False)
    # Separate the QC illustration from the supplied clean dataset, without claiming a full rebuild.
    fig,ax=plt.subplots(figsize=(9,4))
    ax.axis("off")
    labels=[(.12,.72,"Raw observations\n5,045"),(.42,.72,"QC illustration\n4,783 candidates"),(.12,.25,"Supplied clean data\n4,269"),(.42,.25,"Common model input\n4,029"),(.76,.25,"Train / Val / Test\n2620 / 743 / 666")]
    for x,y,s in labels:
        ax.text(x,y,s,ha="center",va="center",transform=ax.transAxes,bbox=dict(boxstyle="round,pad=.6",fc="white",ec="#11263D"))
    for x1,y,x2 in [(.23,.72,.31),(.23,.25,.31),(.54,.25,.64)]:
        ax.annotate("",xy=(x2,y),xytext=(x1,y),xycoords="axes fraction",arrowprops={"arrowstyle":"->","color":"#11263D"})
    ax.text(.56,.51,"Separate supplied dataset; not rebuilt from QC in this exercise",ha="center",transform=ax.transAxes,fontsize=9)
    ax.text(.5,.02,"Synthetic educational data; reference analysis flow",ha="center",transform=ax.transAxes,fontsize=9)
    export(fig,"fig04_pipeline")
    save_json(d/"figure_provenance.json",{"source":source,"predictions":str(predfile.relative_to(ROOT)),"metrics":str(metricfile.relative_to(ROOT))})
    print("Day 4 figures written:",d)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--day",choices=["1","2","3","4","5","all"],required=True)
    parser.add_argument("--figure-source",choices=["fresh","reference"],default="reference")
    args=parser.parse_args()
    if args.day in ("1","all"): day1()
    if args.day in ("2","all"): day2()
    if args.day in ("3","all"): day3()
    if args.day in ("4","all"): day4("fresh" if args.day=="all" else args.figure_source)
    if args.day=="5":
        print("Use practice/REPORT_TEMPLATE.md and the Day 1-4 evidence; run --day all to reproduce results first.")

if __name__=="__main__":
    main()
