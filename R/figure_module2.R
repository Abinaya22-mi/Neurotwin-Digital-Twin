library(ggplot2)

dir.create("results/figures", showWarnings = FALSE, recursive = TRUE)

go <- read.csv("results/enrichment/GO_BP.csv")

go <- go[order(go$Combined.Score, decreasing = TRUE), ]
go <- head(go, 15)

go$Term <- gsub("\\s*\\(GO:[0-9]+\\)", "", go$Term)
go$Term <- sapply(go$Term, function(x)
  paste(strwrap(x, width = 30), collapse = "\n"))

go$Term <- factor(go$Term, levels = rev(go$Term))

p <- ggplot(go,
            aes(x = Combined.Score,
                y = Term,
                size = Odds.Ratio,
                colour = Adjusted.P.value)) +

    geom_point(alpha = 0.9) +

    scale_colour_gradient(
        low = "red",
        high = "blue",
        name = "Adjusted\nP-value"
    ) +

    scale_size(range = c(4,10)) +

    labs(
        title = "GO Biological Process Enrichment",
        subtitle = "Top 15 enriched biological processes",
        x = "Combined Score",
        y = NULL
    ) +

    theme_bw(base_size = 16) +

    theme(
        plot.title = element_text(face = "bold", hjust = 0.5, size = 22),
        plot.subtitle = element_text(hjust = 0.5, size = 15),
        axis.text.y = element_text(size = 12),
        panel.grid.major.y = element_blank(),
        legend.position = "right"
    )

ggsave(
    "results/figures/Figure2_GO_BP.png",
    p,
    width = 12,
    height = 8,
    dpi = 600
)

cat("Figure 2 completed.\n")

library(ggplot2)

dir.create("results/figures",showWarnings=FALSE,recursive=TRUE)

kegg <- read.csv("results/enrichment/KEGG.csv")

kegg <- kegg[order(kegg$Combined.Score,decreasing=TRUE),]

kegg <- head(kegg,15)

kegg$Term <- gsub("_"," ",kegg$Term)
kegg$Term <- sapply(kegg$Term,function(x)
paste(strwrap(x,35),collapse="\n"))

kegg$Term <- factor(kegg$Term,
levels=rev(kegg$Term))

p <- ggplot(kegg,
aes(Combined.Score,
Term,
fill=-log10(Adjusted.P.value)))+

geom_col(width=.8)+

scale_fill_gradient(
low="#90CAF9",
high="#D32F2F")+

theme_bw(15)+

labs(
title="KEGG Pathway Enrichment",
x="Combined Score",
y=NULL,
fill="-log10(FDR)"
)+

theme(
plot.title=element_text(face="bold",hjust=.5),
axis.text.y=element_text(size=10),
panel.grid.major.y=element_blank()
)

ggsave(
"results/figures/Figure3_KEGG.png",
p,
width=12,
height=8,
dpi=600)

library(ggplot2)

react <- read.csv("results/enrichment/Reactome.csv")

react <- react[order(react$Combined.Score,decreasing=TRUE),]

react <- head(react,15)

react$Term <- sapply(react$Term,function(x)
paste(strwrap(x,35),collapse="\n"))

react$Term <- factor(
react$Term,
levels=rev(react$Term))

p <- ggplot(
react,
aes(
Combined.Score,
Term,
fill=-log10(Adjusted.P.value)))+

geom_col()+

scale_fill_gradient(
low="skyblue",
high="darkred")+

theme_bw(15)+

labs(
title="Reactome Pathway Enrichment",
x="Combined Score",
y=NULL,
fill="-log10(FDR)"
)+

theme(
plot.title=element_text(face="bold",hjust=.5),
panel.grid.major.y=element_blank())

ggsave(
"results/figures/Figure4_Reactome.png",
p,
width=12,
height=8,
dpi=600)

library(igraph)

edges <- read.delim(
"results/ppi/network_edges.tsv")

g <- graph_from_data_frame(
edges[,c("preferredName_A",
"preferredName_B")])

png(
"results/figures/Figure5_PPI.png",
width=2200,
height=2200,
res=300)

plot(
g,
vertex.size=6,
vertex.label.cex=.45,
vertex.color="tomato",
edge.color="grey80",
layout=layout_with_fr(g),
main="Protein-Protein Interaction Network"
)

dev.off()
