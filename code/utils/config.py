MiniLM_L6_PATH = '/mnt/models/LLMs/all-MiniLM-L6-v2'



dataset_name="common2sense"
# dataset_name="plasma"
# dataset_name="today"
# dataset_name="cnn"
# dataset_name="xsum"
# dataset_name="covid"
# dataset_name="expertqa"



dataset_file_dic=f"../../data/"
save_file_dic=f"./results/"


# model_name = 'gpt-4'
# model_name = 'qwen2.5:32b'
model_name = 'qwen2.5:72b'
# model_name='deepseek-chat'

base_url_list = ['XXXX',]
api_key_list =['']

if 'gpt' in model_name:
    api_key = api_key_list[0]
    base_url = base_url_list[0]
elif 'deepseek' in model_name:
    api_key = api_key_list[1][0] if isinstance(api_key_list[1], tuple) else api_key_list[1]
    base_url=base_url_list[1]
else:
    api_key=api_key_list[2],
    base_url=base_url_list[2]


