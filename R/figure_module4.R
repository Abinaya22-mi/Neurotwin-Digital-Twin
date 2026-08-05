library(readr)
library(igraph)

dir.create("results/figures", recursive=TRUE, showWarnings=FALSE)

cat("Creating Figure 21...\n")

edges <- read_csv(
"results/grn/grn_edges.csv",
show_col_types=FALSE
)

g <- graph_from_data_frame(
edges[,1:2],
directed=TRUE
)

png(
"results/figures/Figure21_GRN.png",
width=2200,
height=1800,
res=300
)

plot(
g,
vertex.size=8,
vertex.label.cex=0.55,
vertex.color="steelblue",
vertex.label.color="black",
edge.arrow.size=0.2,
main="Gene Regulatory Network"
)

dev.off()

cat("Figure 21 completed.\n")

library(readr)
library(ggplot2)

dir.create("results/figures", recursive=TRUE, showWarnings=FALSE)

cat("Creating Figure 22...\n")

mr <- read_csv(
"results/grn/master_regulators.csv",
show_col_types=FALSE
)

mr <- mr[order(-mr$Degree), ]

top <- head(mr,15)

p <- ggplot(
top,
aes(
x=reorder(Gene,Degree),
y=Degree
)
)+
geom_col(fill="steelblue")+
coord_flip()+
theme_classic(base_size=12)+
labs(
title="Top Master Regulators",
x="Gene",
y="Normalized Degree"
)

ggsave(
"results/figures/Figure22_MasterRegulators.png",
p,
width=8,
height=6,
dpi=600
)

cat("Figure 22 completed.\n")
library(readr)
library(ggplot2)

cat("Creating Figure 23...\n")

df <- read_csv("results/digital_twin/digital_twin_summary.csv",
               show_col_types = FALSE)

plot <- ggplot(df, aes(x = Disease, y = Improvement, fill = Disease)) +
  geom_col(width = 0.5) +
  geom_text(aes(label = round(Improvement,1)), vjust = -0.5, size = 4) +
  theme_classic(base_size = 12) +
  labs(title = "Digital Twin Improvement",
       x = "",
       y = "Neuron Recovery")

ggsave("results/figures/Figure23_DigitalTwinSummary.png",
       plot,
       width = 7,
       height = 5,
       dpi = 600)

cat("Figure 23 completed.\n")

library(readr)
library(tidyr)
library(ggplot2)

cat("Creating Figure 24...\n")

drug <- read_csv("results/drug/drug_simulation.csv",
                 show_col_types = FALSE)

drug_long <- pivot_longer(
  drug,
  cols = -Time,
  names_to = "Variable",
  values_to = "Value"
)

plot <- ggplot(drug_long,
               aes(Time, Value, colour = Variable)) +
  geom_line(linewidth = 1) +
  theme_classic(base_size = 12) +
  labs(title = "Drug Simulation Dynamics")

ggsave("results/figures/Figure24_DrugSimulation.png",
       plot,
       width = 8,
       height = 5,
       dpi = 600)

cat("Figure 24 completed.\n")
library(readr)
library(ggplot2)

cat("Creating Figure 25...\n")

df <- read_csv("results/machine_learning/feature_importance.csv",
               show_col_types = FALSE)

plot <- ggplot(df,
               aes(reorder(Feature, Importance),
                   Importance,
                   fill = Importance)) +
  geom_col() +
  coord_flip() +
  scale_fill_gradient(low = "skyblue",
                      high = "firebrick") +
  theme_classic(base_size = 12) +
  labs(title = "Machine Learning Feature Importance",
       x = "",
       y = "Importance")

ggsave("results/figures/Figure25_FeatureImportance.png",
       plot,
       width = 7,
       height = 5,
       dpi = 600)

cat("Figure 25 completed.\n")
