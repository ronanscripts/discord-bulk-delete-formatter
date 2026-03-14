import os
import json

messages_dir = r"PATH"  # your data package path
result = {}

for folder in os.listdir(messages_dir):
    folder_path = os.path.join(messages_dir, folder)
    if folder.startswith('c') and os.path.isdir(folder_path):
        channel_file = os.path.join(folder_path, 'channel.json')
        messages_file = os.path.join(folder_path, 'messages.json')

        channel_id = None
        if os.path.exists(channel_file):
            try:
                with open(channel_file, 'r', encoding='utf-8') as f:
                    ch = json.load(f)
                channel_id = str(ch.get('id') or ch.get('ID') or '').strip()
            except (json.JSONDecodeError, IOError):
                pass

        # Fall back to folder name if channel.json is missing or invalid
        if not channel_id:
            channel_id = folder[1:]

        if os.path.exists(messages_file):
            try:
                with open(messages_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)

                ids = []
                for msg in data:
                    if isinstance(msg, dict):
                        if 'ID' in msg:
                            ids.append(str(msg['ID']))
                        elif 'id' in msg:
                            ids.append(str(msg['id']))

                if ids:
                    result[channel_id] = ids
            except (json.JSONDecodeError, IOError):
                pass  # skip invalid or missing files

output_file = os.path.join(os.path.dirname(
    __file__), 'channel_message_ids.json')
with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(result, f, indent=2, ensure_ascii=False)

print(f"Wrote {len(result)} channels to {output_file}")
