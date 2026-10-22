# Aerosafe_nlp

Natural language processing project looking into information retrieval from aviation incident reports.



run this in the terminal to get the dataset
git clone https://github.com/qge/ASRS.git

afterwards run this in venv to get the gliner model, make sure to run it in a folder called model, next to the gliner notebook:
set HF_HUB_DISABLE_XET=1
hf download urchade/gliner_medium-v2.1 --local-dir gliner_medium_v2.1


for the bert model go https://huggingface.co/google-bert/bert-base-cased/tree/main
and download the config.json, model.safetensors, tokenizer_config.json, tokenizer.json and vocab.txt, put them in a model folder next to the notebook