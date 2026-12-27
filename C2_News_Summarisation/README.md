# C2 News Summarisation

Generate a sentence per BBC XSum article using ROUGE F1.

Compare Lead-1, attention GRU, T5-small. See [data instructions](data/README.md). Install the [dependencies](../requirements.txt) and run [the notebook](C2_News_Summarisation.ipynb) here in order. Retrain to reconstruct models. Review outputs before use.

Use a fresh GPU runtime. Keep last and best checkpoints on persistent storage. The revised notebook has no verified loss curves, generated text or test scores yet.
