import os
from dotenv import load_dotenv
load_dotenv('.env')

cfg = {
    'openrouter_api_key': os.getenv('OPENROUTER_API_KEY', '').strip(),
    'openrouter_model': os.getenv('OPENROUTER_MODEL', 'deepseek/deepseek-chat'),
}

print('DEBUG:')
print('  api_key exists:', bool(cfg['openrouter_api_key']))
print('  api_key value:', cfg['openrouter_api_key'][:10] + '...')
print('  if not cfg:', not cfg['openrouter_api_key'])