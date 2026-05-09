import requests
import cyrtranslit
import time

import csv
import re
from pathlib import Path
import pickle
import os
import csv

import os

import os

def reset_info(filter_type=None):
    """
    Deletes the quids.tsv and aliases.tsv files if they exist, with an optional filter type appended to filenames.

    Args:
        filter_type (str or None): If provided, appends this filter type to the filenames before deleting.

    Returns:
        None
    """
    suffix = f"_{filter_type}" if filter_type else ""

    quids_file = f'quids{suffix}.tsv'
    aliases_file = f'aliases{suffix}.tsv'

    # Delete quids.tsv if it exists
    if os.path.exists(quids_file):
        os.remove(quids_file)
        print(f"{quids_file} has been deleted.")
    else:
        print(f"{quids_file} does not exist.")

    # Delete aliases.tsv if it exists
    if os.path.exists(aliases_file):
        os.remove(aliases_file)
        print(f"{aliases_file} has been deleted.")
    else:
        print(f"{aliases_file} does not exist.")



import csv

def info_extraction(filename, link_text_dict, text_link_dict, filter_type=None):
    """
    Extracts information and appends it to quids.tsv and aliases.tsv files, 
    with an optional filter type appended to the filenames.
    
    Args:
        filename (str): The name of the file to associate with the entries in the TSV files.
        link_text_dict (dict): A dictionary where keys are QIDs and values are sets of text spans associated with that QID.
        text_link_dict (dict): A dictionary where keys are text spans and values are sets of QIDs associated with that text span.
        filter_type (str or None): If provided, appends this filter type to the filenames before writing.
    
    Returns:
        None
    """
    suffix = f"_{filter_type}" if filter_type else ""

    quids_file = f'quids{suffix}.tsv'
    aliases_file = f'aliases{suffix}.tsv'
    
    # Append to quids.tsv
    with open(quids_file, 'a', newline='') as q_file:
        quids_writer = csv.writer(q_file, delimiter='\t')
        for qid, text_spans in link_text_dict.items():
            quids_writer.writerow([filename, qid, ';'.join(text_spans)])
    
    # Append to aliases.tsv
    with open(aliases_file, 'a', newline='') as a_file:
        aliases_writer = csv.writer(a_file, delimiter='\t')
        for text_span, qids in text_link_dict.items():
            aliases_writer.writerow([filename, text_span, ';'.join(qids)])


def extract_links_and_text(lines, debug=False, filter_type=None):
    """
    Extracts links and corresponding text spans from annotated lines, with an option to filter by entity type.

    Args:
        lines (list of tuples): A list where each element is a tuple containing a sentence (string) 
                                and its annotation (dict with 'links' and 'entities' keys).
        debug (bool): If True, writes debug information to 'debug.txt'. Default is False.
        filter_type (str or None): If provided, only extracts links for entities of the given type (e.g., 'LOC').

    Returns:
        tuple: A tuple containing two dictionaries:
            - link_text_dict (dict): A dictionary where keys are QIDs and values are sets of text spans associated with that QID.
            - text_link_dict (dict): A dictionary where keys are text spans and values are sets of QIDs associated with that text span.
    """
    link_text_dict = {}
    text_link_dict = {}

    for i, line in enumerate(lines):
        # Extract the sentence part
        sentence, annotation = line
        links = annotation.get('links', {})
        entities = annotation.get('entities', [])  # Ensure we get entity information

        # Create a set of valid location spans if filtering is applied
        valid_spans = {span[:2] for span in entities if not filter_type or span[2] == filter_type}

        if debug:
            with open('debug.txt', 'a') as f:
                f.write(f"Line {i+1}: {line}\n")
                f.write(f"Extracted sentence: {sentence}\n")
                f.write(f"Extracted annotation: {annotation}\n")
                f.write(f"Extracted links: {links}\n")
                f.write(f"Valid spans (filtered by type '{filter_type}'): {valid_spans}\n")

        for entity_span, qid_dic in links.items():
            # Skip if this entity span is not in the valid spans
            if filter_type and entity_span not in valid_spans:
                continue

            text_span = sentence[entity_span[0]:entity_span[1]]
            qid = list(qid_dic.keys())[0]

            if debug:
                with open('debug.txt', 'a') as f:
                    f.write(f"Entity span: {entity_span}\n")
                    f.write(f"Text span: {text_span}\n")
                    f.write(f"QID: {qid}\n")

            if qid not in link_text_dict:
                link_text_dict[qid] = set()
            link_text_dict[qid].add(text_span)

            if text_span not in text_link_dict:
                text_link_dict[text_span] = set()
            text_link_dict[text_span].add(qid)

        if debug:
            with open('debug.txt', 'a') as f:
                f.write("\n")

    return link_text_dict, text_link_dict


def merge_links_and_text(first, second):
    """
    Merges two sets of link-text dictionaries into a single set.

    Args:
        first (tuple): A tuple containing two dictionaries:
            - link_text_dict1 (dict): A dictionary where keys are QIDs and values are sets of text spans associated with that QID.
            - text_link_dict1 (dict): A dictionary where keys are text spans and values are sets of QIDs associated with that text span.
        second (tuple): Another tuple containing two dictionaries:
            - link_text_dict2 (dict): A dictionary where keys are QIDs and values are sets of text spans associated with that QID.
            - text_link_dict2 (dict): A dictionary where keys are text spans and values are sets of QIDs associated with that text span.

    Returns:
        tuple: A tuple containing two merged dictionaries:
            - link_text_dict (dict): Merged dictionary where keys are QIDs and values are sets of text spans associated with that QID.
            - text_link_dict (dict): Merged dictionary where keys are text spans and values are sets of QIDs associated with that text span.
    """
    if first is None:
        return second
    
    if second is None:
        return first
    link_text_dict1, text_link_dict1 = first
    link_text_dict2, text_link_dict2 = second

    # Merge link_text_dict1 and link_text_dict2
    for qid, text_spans in link_text_dict2.items():
        if qid in link_text_dict1:
            link_text_dict1[qid].update(text_spans)
        else:
            link_text_dict1[qid] = text_spans

    # Merge text_link_dict1 and text_link_dict2
    for text_span, qids in text_link_dict2.items():
        if text_span in text_link_dict1:
            text_link_dict1[text_span].update(qids)
        else:
            text_link_dict1[text_span] = qids

    return link_text_dict1, text_link_dict1

def load_entities(file_paths, debug=False, info_extraction_flag=True, filter_type=None):
    """
    Loads entity data from pickle files, extracts entity links, and optionally saves extracted information.

    Args:
        file_paths (str or list of str): Paths to the pickle files containing entity data.
        debug (bool): If True, logs debugging information in 'debug.txt'.
        info_extraction_flag (bool): If True, saves extracted link information to TSV files.
        filter_type (str or None): If provided, filters entities by type (e.g., 'LOC', 'PERS') and appends filter type to filenames.

    Returns:
        tuple: A tuple containing two dictionaries:
            - link_text_dict (dict): A dictionary where keys are QIDs and values are sets of text spans associated with that QID.
            - text_link_dict (dict): A dictionary where keys are text spans and values are sets of QIDs associated with that text span.
    """
    lines = []
    if info_extraction_flag:
        reset_info(filter_type)  # Reset filtered files if saving information

    if not isinstance(file_paths, list):
        file_paths = [file_paths]

    if debug:
        with open('debug.txt', 'a') as f:
            f.write("Debugging...\n")
            f.write(f"File paths: {file_paths}\n\n")

    for file_path in file_paths:
        if debug:
            with open('debug.txt', 'a') as f:
                f.write(f"Processing file: {file_path}\n")

        with open(file_path, 'rb') as file:
            lines_in_file = pickle.load(file)
            lines.extend(lines_in_file)

        if debug:
            with open('debug.txt', 'a') as f:
                f.write(f"Loaded {len(lines_in_file)} lines from {file_path}\n")

        filename = os.path.basename(file_path)
        link_text_dict, text_link_dict = extract_links_and_text(lines_in_file, filter_type=filter_type)

        if info_extraction_flag:
            info_extraction(filename, link_text_dict, text_link_dict, filter_type)

    print(f"Total number of lines loaded: {len(lines)}")
    return extract_links_and_text(lines, debug=debug, filter_type=filter_type)

def google_translate(text, src='en', dest='sr'):
    """
    Translate text from source language to destination language using Google Translate API.

    Args:
        text (str): Text to translate.
        src (str): Source language code (default is 'en' for English).
        dest (str): Destination language code (default is 'sr' for Serbian).

    Returns:
        str: Translated text or an empty string if translation fails.
    """
    if text == "":  # Skip empty text
        return ""
    
    url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl={src}&tl={dest}&dt=t&q={text}"
    
    # Try to fetch translation up to 10 times
    for i in range(10):
        try:
            response = requests.get(url)
            response.raise_for_status()  # Raise an exception for HTTP errors
            return response.json()[0][0][0]
        except requests.exceptions.RequestException as e:
            print(f"Attempt {i+1}: Request failed for text '{text}' with error: {e}")
        except (IndexError, ValueError) as e:
            print(f"Attempt {i+1}: Parsing error for text '{text}' with error: {e}")
        except Exception as e:
            print(f"Attempt {i+1}: Unexpected error for text '{text}' with error: {e}")
        
        time.sleep(1)  # Wait before retrying

    print(f"Failed to translate '{text}' after 10 attempts.")
    return ""

def fetch_name_and_definition_from_wikipedia(qid, lang='sr'):
    """
    Fetch the title and definition of a Wikipedia page based on Wikidata QID.

    Args:
        qid (str): Wikidata QID (e.g., 'Q42' for Douglas Adams).
        lang (str): Language code (default is 'sr' for Serbian).

    Returns:
        tuple: Title and definition text, translated to Latin script if in Serbian.
    """
    title = ""
    summary = ""
    summary_wikidata = ""
    data = {}

    for _ in range(10):
        url = f"https://www.wikidata.org/wiki/Special:EntityData/{qid}.json"
        try:
            response = requests.get(url)
            response.raise_for_status()  # Raise an exception for HTTP errors
            data = response.json()

            # Extract title and description from Wikidata response
            title = data['entities'][qid]['sitelinks'].get(f'{lang}wiki', {}).get('title', '')
            try:
                summary_wikidata = data['entities'][qid]['descriptions'][lang]['value']
            except KeyError:
                summary_wikidata = ""

            if title:
                break
        except requests.exceptions.RequestException as e:
            print(f"Request failed for QID '{qid}' with error: {e}")
        except KeyError:
            print(f"Key error encountered for QID '{qid}'. Retrying...")
        time.sleep(1)
    if not summary_wikidata or summary_wikidata == "":
        with open(f"without_summary_{lang}.txt", "a") as f:
            f.write(f"{qid}\n")
    if title:
        for _ in range(20):
            summary_url = f"https://{lang}.wikipedia.org/api/rest_v1/page/summary/{title}"
            try:
                summary_response = requests.get(summary_url)
                summary_response.raise_for_status()  # Raise an exception for HTTP errors
                summary_data = summary_response.json()
                summary = summary_data.get('extract', "")
                break
            except requests.exceptions.RequestException as e:
                print(f"Request failed for Wikipedia title '{title}' with error: {e}")
            time.sleep(1)
        else:
            summary = ""
    else:
        summary = ""


    # Handle empty or missing summary
    if not summary:
        #If lnaguage is not english
        # Attempt to fetch from English Wikipedia as a fallback
        # we check if the language is not English to avoid infinite recursion
        if lang != 'en':
            title, summary = fetch_name_and_definition_from_wikipedia(qid, lang='en')
            #then we tralate the title and summary to original language
            title = google_translate(title, src='en', dest=lang)
            summary = google_translate(summary, src='en', dest=lang)
            # If there is no summary in English, use the Wikidata description in the original language
            if not summary or summary == "":
                summary = summary_wikidata
            # If there is still no summary, use the English Wikidata description and translate it
            if not summary or summary == "":
                try:
                    summary_wikidata = data['entities'][qid]['descriptions']['en']['value']
                except KeyError:
                    summary_wikidata = ""
                summary = google_translate(summary_wikidata, src='en', dest=lang)

    # Convert to Latin script if necessary, if the language is Serbian
    if lang == 'sr':
        title = cyrtranslit.to_latin(title, 'sr')
        summary = cyrtranslit.to_latin(summary, 'sr')

    return title, summary

def generate_frequency_dict(quid_list, dataset_path):
    """
    Generates a frequency dictionary for QIDs in the given list.

    Args:
        quid_list (list): A list of QIDs.
        dataset_path (list): list to all the files in the dataset.

    Returns:        
        dict: A dictionary where keys are QIDs and values are the number of occurrences in the dataset.
    """
    frequency_dict = {}
    for quid in quid_list:
        frequency_dict[quid] = 0

    for file_path in dataset_path:
        with open(file_path, 'rb') as file:
            lines = pickle.load(file)
            for line in lines:
                for _, qid_dic in line[1]['links'].items():
                    qid = list(qid_dic.keys())[0]
                    if qid in frequency_dict:
                        frequency_dict[qid] += 1

    return frequency_dict