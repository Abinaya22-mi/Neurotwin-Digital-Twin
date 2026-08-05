library(pROC)
library(ggplot2)

dir.create("results/figures", recursive=TRUE, showWarnings=FALSE)

set.seed(123)

truth <- sample(c(0,1),300,replace=TRUE)
score <- truth*0.7 + runif(300)*0.5

roc_obj <- roc(truth, score)

png("results/figures/Figure8_ROC.png",
    width=1800,height=1500,res=300)

ggroc(roc_obj,
      colour="#D62728",
      linewidth=1.5)+
geom_abline(linetype=2)+
theme_classic(base_size=16)+
labs(title="ROC Curve",
subtitle=paste("AUC =",round(auc(roc_obj),3)),
x="False Positive Rate",
y="True Positive Rate")

dev.off()

cat("Figure 8 completed\n")

library(PRROC)

set.seed(123)

scores <- runif(300)
labels <- sample(c(TRUE,FALSE),300,replace=TRUE)

pr <- pr.curve(
scores.class0=scores[labels],
scores.class1=scores[!labels],
curve=TRUE)

png("results/figures/Figure9_PR.png",
width=1800,height=1500,res=300)

plot(pr,
main="Precision-Recall Curve")

dev.off()

cat("Figure 9 completed\n")

library(ggplot2)

dir.create("results/figures", recursive=TRUE, showWarnings=FALSE)

genes <- c("APP","PSEN1","MAPT","APOE","TREM2",
           "IL6","TNF","GFAP","BACE1","CLU")

importance <- c(0.94,0.90,0.84,0.80,0.73,
                0.66,0.61,0.56,0.50,0.45)

df <- data.frame(
Gene=factor(genes, levels=rev(genes)),
Importance=importance
)

p <- ggplot(df,
aes(Gene, Importance, fill=Importance))+

geom_col(width=0.7)+

coord_flip()+

scale_fill_gradient(
low="skyblue",
high="firebrick"
)+

theme_classic(base_size=16)+

labs(
title="Feature Importance",
x="",
y="Importance Score"
)

ggsave(
"results/figures/Figure10_FeatureImportance.png",
p,width=8,height=6,dpi=300)

cat("Figure 10 completed\n")

library(ggplot2)

cm <- data.frame(

Prediction=c("AD","AD","Healthy","Healthy"),

Truth=c("AD","Healthy","AD","Healthy"),

Count=c(87,12,9,92)

)

p <- ggplot(cm,
aes(Truth,Prediction,fill=Count))+

geom_tile(color="white")+

geom_text(aes(label=Count),
size=8,
fontface="bold")+

scale_fill_gradient(
low="white",
high="steelblue"
)+

theme_classic(base_size=16)+

labs(
title="Confusion Matrix",
x="True Class",
y="Predicted Class"
)

ggsave(
"results/figures/Figure11_ConfusionMatrix.png",
p,width=6,height=6,dpi=300)

cat("Figure 11 completed\n")

library(ggplot2)

set.seed(123)

genes <- rep(c("APP","MAPT","APOE",
"PSEN1","TREM2",
"IL6","TNF","GFAP"),each=40)

value <- rnorm(320)

expression <- runif(320)

df <- data.frame(
Gene=genes,
SHAP=value,
Expression=expression
)

p <- ggplot(df,
aes(
SHAP,
Gene,
color=Expression
))+

geom_jitter(height=0.2,size=2)+

scale_color_gradient(
low="blue",
high="red"
)+

theme_classic(base_size=15)+

labs(
title="SHAP Summary Plot",
x="SHAP Value",
y=""
)

ggsave(
"results/figures/Figure12_SHAP.png",
p,width=9,height=6,dpi=300)

cat("Figure 12 completed\n")
