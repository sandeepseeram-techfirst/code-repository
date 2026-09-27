from transformers import pipeline

classifier = pipeline(
    "zero-shot-classification",
    model="facebook/bart-large-mnli",
    device=0,  # GPU; use device=-1 for CPU
)

# 1) Model card example
seq = "one day I will see the world"
print(classifier(seq, ["travel", "cooking", "dancing"])) 

# 2) Multi-label: several classes can be true at once
print(classifier(seq, ["travel", "cooking", "dancing", "exploration"], multi_label=True))

# 3) Your own classes
examples = {
    "The pod keeps going into CrashLoopBackOff after the new image rollout.":
        ["kubernetes", "finance", "cooking", "sports"],
    "Bitcoin dropped 5% as traders priced in rate cuts.":
        ["crypto", "politics", "weather", "machine learning"],
    "We fine-tuned a transformer on 10k labeled support tickets.":
        ["machine learning", "databases", "travel", "security"],
}
for text, labels in examples.items():
    r = classifier(text, labels)
    print(f"\n{text}")
    for l, s in zip(r["labels"], r["scores"]):
        print(f"  {l:20s} {s:.3f}")

# 4) Custom hypothesis template
print(classifier(
    "The service latency spiked after the deploy.",
    ["incident", "feature request", "routine maintenance"],
    hypothesis_template="This message is a {}.",
))