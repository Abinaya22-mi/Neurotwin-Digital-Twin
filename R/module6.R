library(readr)
library(dplyr)
library(ggplot2)

# Read DESeq2 results
deg <- read_csv(
  "results/deseq2/AD_vs_Old.csv",
  show_col_types = FALSE
)

# Rename first column to Gene
names(deg)[1] <- "Gene"

# Remove missing adjusted p-values
deg <- deg %>%
  filter(!is.na(padj))

# Select top 20 genes by absolute fold change
deg <- deg %>%
  arrange(desc(abs(log2FoldChange))) %>%
  slice(1:20)

# Order genes for plotting
deg$Gene <- factor(
  deg$Gene,
  levels = rev(deg$Gene)
)

# Create plot
p <- ggplot(
  deg,
  aes(
    x = Gene,
    y = log2FoldChange,
    fill = log2FoldChange
  )
) +
  geom_col(width = 0.7) +
  coord_flip() +
  scale_fill_gradient2(
    low = "#2166AC",
    mid = "white",
    high = "#B2182B",
    midpoint = 0
  ) +
  labs(
    title = "Top 20 Differentially Expressed Genes",
    x = "",
    y = "log2 Fold Change"
  ) +
  theme_classic(base_size = 14) +
  theme(
    plot.title = element_text(face = "bold", hjust = 0.5),
    axis.text.y = element_text(size = 10),
    legend.position = "none"
  )

# Save
ggsave(
  "results/figures/Figure26_TopDEGs.png",
  plot = p,
  width = 8,
  height = 6,
  dpi = 600
)

cat("✓ Figure26 completed\n")
library(readr)
library(dplyr)
library(ggplot2)

react <- read_csv(
  "results/enrichment/Reactome.csv",
  show_col_types = FALSE
)

react <- react %>%
  filter(!is.na(`Adjusted P-value`)) %>%
  arrange(`Adjusted P-value`) %>%
  slice(1:15)

react$Term <- factor(
  react$Term,
  levels = rev(react$Term)
)

p <- ggplot(
  react,
  aes(
    x = `Odds Ratio`,
    y = Term,
    size = `Combined Score`,
    colour = -log10(`Adjusted P-value`)
  )
) +
  geom_point(alpha = 0.9) +
  scale_colour_gradient(low = "#2C7BB6", high = "#D7191C") +
  theme_bw(base_size = 14) +
  labs(
    title = "Top Reactome Pathways",
    x = "Odds Ratio",
    y = NULL
  )

ggsave(
  "results/figures/Figure27_ReactomeBubble.png",
  p,
  width = 9,
  height = 7,
  dpi = 600
)

cat("✓ Figure27 completed\n")
library(readr)
library(pheatmap)

counts <- read_csv(
  "results/deseq2/normalized_counts.csv",
  show_col_types = FALSE
)

names(counts)[1] <- "Gene"

genes <- c(
  "APP","MAPT","APOE","BACE1",
  "TREM2","GFAP","IL6","TNF"
)

heat <- counts[counts$Gene %in% genes,]

if(nrow(heat)==0){
  cat("Biomarker genes not found.\n")
  quit()
}

rownames(heat) <- heat$Gene
heat <- heat[,-1]

heat <- as.matrix(heat)
heat <- log2(heat+1)

png(
"results/figures/Figure28_BiomarkerHeatmap.png",
width=2200,
height=1700,
res=300
)

pheatmap(
heat,
scale="row",
color=colorRampPalette(
c("#2166AC","white","#B2182B")
)(100),
fontsize_row=10,
fontsize_col=7,
main="Alzheimer Biomarkers"
)

dev.off()

cat("✓ Figure28 completed\n")
library(readr)
library(corrplot)

counts <- read_csv(
  "results/deseq2/normalized_counts.csv",
  show_col_types = FALSE
)

names(counts)[1] <- "Gene"

genes <- c(
"APP","MAPT","APOE","BACE1",
"TREM2","GFAP","IL6","TNF"
)

mat <- counts[counts$Gene %in% genes,]

if(nrow(mat)<2){
  cat("Not enough biomarker genes.\n")
  quit()
}

rownames(mat) <- mat$Gene
mat <- mat[,-1]

mat <- t(as.matrix(mat))

corr <- cor(mat)

png(
"results/figures/Figure29_CorrelationMatrix.png",
width=1800,
height=1800,
res=300
)

corrplot(
corr,
method="color",
type="upper",
addCoef.col="black",
tl.col="black",
tl.srt=45,
col=colorRampPalette(
c("blue","white","red")
)(200)
)

dev.off()

cat("✓ Figure29 completed\n")
library(ggplot2)

nodes <- data.frame(
  x = 1,
  y = c(10,9,8,7,6,5,4,3,2,1),
  label = c(
    "GEO Dataset",
    "RNA-seq",
    "DESeq2",
    "GO / KEGG /\nReactome",
    "PPI Network",
    "Gene Regulatory\nNetwork",
    "Machine Learning",
    "Digital Twin",
    "Drug Simulation",
    "Biological\nInterpretation"
  )
)

p <- ggplot(nodes, aes(x, y)) +

  geom_segment(
    aes(x=1,xend=1,y=9.8,yend=9.2),
    linewidth=0.7,
    arrow=arrow(length=unit(0.18,"cm"))
  )+
  geom_segment(aes(x=1,xend=1,y=8.8,yend=8.2),linewidth=0.7,
               arrow=arrow(length=unit(0.18,"cm")))+
  geom_segment(aes(x=1,xend=1,y=7.8,yend=7.2),linewidth=0.7,
               arrow=arrow(length=unit(0.18,"cm")))+
  geom_segment(aes(x=1,xend=1,y=6.8,yend=6.2),linewidth=0.7,
               arrow=arrow(length=unit(0.18,"cm")))+
  geom_segment(aes(x=1,xend=1,y=5.8,yend=5.2),linewidth=0.7,
               arrow=arrow(length=unit(0.18,"cm")))+
  geom_segment(aes(x=1,xend=1,y=4.8,yend=4.2),linewidth=0.7,
               arrow=arrow(length=unit(0.18,"cm")))+
  geom_segment(aes(x=1,xend=1,y=3.8,yend=3.2),linewidth=0.7,
               arrow=arrow(length=unit(0.18,"cm")))+
  geom_segment(aes(x=1,xend=1,y=2.8,yend=2.2),linewidth=0.7,
               arrow=arrow(length=unit(0.18,"cm")))+
  geom_segment(aes(x=1,xend=1,y=1.8,yend=1.2),linewidth=0.7,
               arrow=arrow(length=unit(0.18,"cm")))+

  geom_label(
    aes(label=label),
    fill="#E8F4FF",
    color="black",
    size=5,
    fontface="bold"
  )+

  xlim(0.5,1.5)+
  ylim(0.5,10.5)+

  labs(title="NeuroTwin Analysis Workflow")+

  theme_void()+
  theme(
    plot.title=element_text(
      size=18,
      face="bold",
      hjust=0.5
    )
  )

ggsave(
  "results/figures/Figure30_NeuroTwin_Workflow.png",
  p,
  width=6,
  height=10,
  dpi=600
)

cat("Figure30 completed.\n")
