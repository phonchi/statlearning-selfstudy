"""第 12 章整節重寫（unsup_deepen）共用的小工具。

`old` 一律是上游各層（enrich_unsup 本體 → reading_flow → teaching_scope → lecture_alignment_ch12）
跑完後的 BODIES 快照；這裡只從裡面「取出」可重用的元件與段落，不修改它。
"""
from ens_common import _div_block, grab_details, grab_viz  # noqa: F401
from lib import card, detail, info, info_card, lab_code, lab_output, proof, qa, quiz, rows_card, svg, table, viz  # noqa: F401
from svm_common import grab_block, grab_qa, grab_quiz, links, qa_wrap  # noqa: F401

CH = 12
LAB = "Ch12-unsup-lab-zh.ipynb"


def chunk(cell, start=None, end=None):
    s = lab_code(CH, cell)
    if start is not None:
        s = s[s.index(start):]
    if end is not None:
        s = s[:s.index(end)]
    return s.rstrip()


def lab(label, cell, out=None, start=None, end=None, note=None):
    """一張第 12 章 lab 程式卡：程式逐字取自儲存格 cell，輸出逐字取自儲存格 out。"""
    return card(label, chunk(cell, start, end), lab_output(CH, out) if out else None,
                note=note, src=f"<code>{LAB}</code> · 儲存格 {cell}")


A = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'  # noqa: E731
SEC = lambda sid, t: f'<a href="#{sid}">{t}</a>'  # noqa: E731  節名連結（不要寫 P01 之類的編號）

# 講義 12（2026-12-01 版）的 55 個內嵌連結，鍵名對應 tools/verification/ch12-unsup-deepen-20261201/sources/
URL = {
    # PCA 與矩陣補全（p.9–34）
    "tds_pca": "https://towardsdatascience.com/visualising-high-dimensional-datasets-using-pca-and-t-sne-in-python-8ef87e7915b",
    "se153928": "https://stats.stackexchange.com/questions/153928/why-are-principal-component-scores-uncorrelated",
    "se123318": "https://stats.stackexchange.com/questions/123318/why-are-there-only-n-1-principal-components-for-n-data-if-the-number-of-dime",
    "usarrests": "https://islp.readthedocs.io/en/latest/datasets/USArrests.html",
    "se32174": "https://stats.stackexchange.com/questions/32174/pca-objective-function-what-is-the-connection-between-maximizing-variance-and-m",
    "se93845": "https://stats.stackexchange.com/questions/93845/how-to-perform-cross-validation-for-pca-to-determine-the-number-of-principal-com",
    "gic": "https://link.springer.com/article/10.1007/s00362-021-01276-7",
    "se134282": "https://stats.stackexchange.com/questions/134282/relationship-between-svd-and-pca-how-to-use-svd-to-perform-pca",
    "cookbook": "https://www.math.uwaterloo.ca/~hwolkowi/matrixcookbook.pdf",
    "wilkinson": "https://rich-d-wilkinson.github.io/MATH3030/4.2-pca-a-formal-description-with-proofs.html",
    "fastai": "https://github.com/fastai/numerical-linear-algebra",
    "wiki_mc": "https://en.wikipedia.org/wiki/Matrix_completion",
    # 流形學習與 t-SNE（p.40–53）
    "twblogs": "https://www.twblogs.net/a/5bcb6b332b7177796822b307",
    "smallvis": "https://jlmelville.github.io/smallvis/",
    "linderman": "https://epubs.siam.org/doi/pdf/10.1137/18M1216134",
    "dashtsne": "https://dash.gallery/dash-tsne/",
    "optsne": "https://github.com/omiq-ai/Multicore-opt-SNE",
    "bhtsne": "https://lvdmaaten.github.io/publications/papers/JMLR_2014.pdf",
    "distill": "https://distill.pub/2016/misread-tsne/",
    "kobak": "https://www.nature.com/articles/s41467-019-13056-x",
    "opentsne": "https://opentsne.readthedocs.io/en/latest/tsne_algorithm.html",
    "fitsne": "https://github.com/KlugerLab/FIt-SNE",
    "umap": "https://umap-learn.readthedocs.io/en/latest/",
    "ptsne": "https://lvdmaaten.github.io/publications/papers/AISTATS_2009.pdf",
    "arora": "https://proceedings.mlr.press/v75/arora18a/arora18a.pdf",
    "umap_clust": "https://umap-learn.readthedocs.io/en/latest/clustering.html",
    # 分群（p.54–92）
    "wiki_cluster": "https://en.wikipedia.org/wiki/Cluster_analysis",
    "metric_learn": "https://contrib.scikit-learn.org/metric-learn/introduction.html",
    "sk_cluster": "https://scikit-learn.org/stable/modules/clustering.html",
    "fuzzy": "https://en.wikipedia.org/wiki/Fuzzy_clustering",
    "se489459": "https://stats.stackexchange.com/questions/489459/in-cluster-analysis-how-does-gaussian-mixture-model-differ-from-k-means-when-we",
    "nh_kmeans": "https://www.naftaliharris.com/blog/visualizing-k-means-clustering/",
    "divisive": "https://chih-ling-hsu.github.io/2017/09/01/Divisive-Clustering",
    "featagg": "https://scikit-learn.org/stable/modules/generated/sklearn.cluster.FeatureAgglomeration.html",
    "ward506": "https://jbhender.github.io/Stats506/F18/GP/Group10.html",
    "wiki_dbscan": "https://en.wikipedia.org/wiki/DBSCAN",
    "nh_dbscan": "https://www.naftaliharris.com/blog/visualizing-dbscan-clustering/",
    "wiki_spectral": "https://en.wikipedia.org/wiki/Spectral_clustering",
    "hdbscan_med": "https://axk51013.medium.com/2021%E5%B9%B4%E8%B3%87%E6%96%99%E7%A7%91%E5%AD%B8%E5%AE%B6%E5%BF%85%E5%82%99%E5%88%86%E7%BE%A4%E6%B3%95hdbscan%E7%B0%A1%E4%BB%8B-fba8287e666c",
    "sk_metrics": "https://scikit-learn.org/stable/modules/metrics.html#metrics",
    "se723": "https://stats.stackexchange.com/questions/723/how-can-i-test-whether-my-clustering-of-binary-data-is-significant",
    "kmodes": "https://github.com/nicodv/kmodes",
    "nature_mixed": "https://www.nature.com/articles/s41598-021-83340-8",
    "prince": "https://github.com/MaxHalford/prince#factor-analysis-of-mixed-data-famd",
    "math608": "https://phonchi.github.io/nsysu-math608/materials/",
    # 附錄（p.96–103）
    "tensorly": "https://tensorly.org/stable/index.html",
    "sk_manifold": "https://scikit-learn.org/stable/modules/manifold.html",
    "smallvis_spec": "https://jlmelville.github.io/smallvis/spectral.html",
    "cs229": "https://cs229.stanford.edu/syllabus.html",
    "cs229_7b": "https://cs229.stanford.edu/notes2021fall/cs229-notes7b.pdf",
    "vbgmm": "https://scikit-learn.org/stable/modules/mixture.html#variational-bayesian-gaussian-mixture",
    "bert": "https://speech.ee.ntu.edu.tw/~hylee/ml/ml2021-course-data/bert_v8.pdf",
    "med_cv7": "https://medium.com/temp08050309-devpblog/cv-7-segmentation-as-clustering-k-means-mixture-of-gaussians-mean-shift-fe94d39bd2fc",
    "tds_5": "https://towardsdatascience.com/the-5-clustering-algorithms-data-scientists-need-to-know-a36d136ef68",
}
