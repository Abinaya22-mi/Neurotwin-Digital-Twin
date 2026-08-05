library(readr)
library(pheatmap)

dir.create("results/figures", showWarnings=FALSE)

mat <- read.csv("results/deseq2/normalized_counts.csv",
                row.names=1,
                check.names=FALSE)

deg <- read.csv("results/deseq2/AD_vs_Old.csv",
                row.names=1)

deg <- deg[order(deg$padj),]

genes <- intersect(rownames(deg)[1:20], rownames(mat))

m <- as.matrix(mat[genes,])

m <- log2(m+1)

png("results/figures/Figure16_TopDEG_Heatmap.png",
    width=2200,height=1800,res=300)

pheatmap(
m,
scale="row",
fontsize_row=10,
fontsize_col=8,
border_color="grey70",
treeheight_row=45,
treeheight_col=45,
angle_col=90
main="Top 20 Differentially Expressed Genes"
)

dev.off()

cat("Figure16 completed\n")

library(ggplot2)

deg <- read.csv("results/deseq2/AD_vs_Old.csv")

deg$Mean <- log10(deg$baseMean + 1)
deg$Significant <- ifelse(deg$padj < 0.05,
                          "Significant",
                          "Not Significant")

p <- ggplot(deg,
aes(Mean,
log2FoldChange,
color=Significant))+

geom_point(
size=1.3,
alpha=0.55
)+

geom_hline(
yintercept=c(-1,1),
linetype="dashed",
color="black"
)+

scale_color_manual(values=c(
"grey70",
"#D73027"
))+

theme_classic(base_size=14)+

theme(
legend.position="right",
plot.title=element_text(face="bold",size=16),
axis.title=element_text(face="bold"),
legend.title=element_blank()
)+

labs(
title="MA Plot",
x="log10(Base Mean)",
y="log2 Fold Change"
)

ggsave(
"results/figures/Figure17_MAplot.png",
p,
dpi=600,
width=8,
height=6
)
library(ggplot2)

mat <- read.csv(
"results/deseq2/normalized_counts.csv",
row.names=1,
check.names=FALSE
)

mat <- log2(mat+1)

pc <- prcomp(t(mat),scale.=TRUE)

df <- data.frame(pc$x)

df$Sample <- rownames(df)

png(
"results/figures/Figure18_PCA.png",
width=2200,
height=1800,
res=300
)

ggplot(df,
aes(PC1,PC2))+

geom_point(size=3,color="steelblue")+

geom_text(
aes(label=Sample),
size=2.5,
vjust=-0.7
)+

theme_classic(base_size=14)+

labs(
title="Principal Component Analysis"
)

dev.off()

cat("Figure18 completed\n")

library(readr)
library(ggplot2)

go <- read_csv(
"results/enrichment/GO_BP.csv",
show_col_types=FALSE
)

go <- head(go[order(go$`Adjusted P-value`),],20)

go$Term <- factor(go$Term,
levels=rev(go$Term))

p <- ggplot(go,
aes(
Odds.Ratio <- `Odds Ratio`,
Term,
size=`Combined Score`,
colour=-log10(`Adjusted P-value`)
))+
geom_point(alpha=0.9)+
scale_colour_gradient(
low="steelblue",
high="red"
)+
theme_classic(base_size=13)+
labs(
title="GO Biological Process Enrichment",
x="Odds Ratio",
y=""
)

ggsave(
"results/figures/Figure19_GO_Bubble.png",
p,
width=9,
height=7,
dpi=600
)

cat("Figure19 completed\n")

library(readr)
library(ggplot2)

kegg <- read_csv(
"results/enrichment/KEGG.csv",
show_col_types=FALSE
)

kegg <- head(kegg[order(kegg$`Adjusted P-value`),],20)

kegg$Term <- factor(
kegg$Term,
levels=rev(kegg$Term)
)

p <- ggplot(
kegg,
aes(
`Odds Ratio`,
Term,
size=`Combined Score`,
colour=-log10(`Adjusted P-value`)
)
)+
geom_point(alpha=0.9)+
scale_colour_gradient(
low="steelblue",
high="red"
)+
theme_classic(base_size=13)+
labs(
title="KEGG Pathway Enrichment",
x="Odds Ratio",
y=""
)

ggsave(
"results/figures/Figure20_KEGG_Bubble.png",
p,
width=9,
height=7,
dpi=600
)

cat("Figure20 completed\n")
