import time

import streamlit as st
import replicate

st.markdown('# :rainbow[AI Picture Generator]')

REPLICATE_API_TOKEN = st.secrets['REPLICATE_API_TOKEN']


def configure_sidebar():
    with st.sidebar:
        with st.form('my_form'):
            width = st.number_input('Picture width', min_value=256, max_value=2048, value=1024, step=16)
            height = st.number_input('Picture height', min_value=256, max_value=2048, value=1024,  step=16)
            prompt = st.text_area('Describe what picture to generate')
            submit = st.form_submit_button('Submit', type = 'primary')
            return {
                'width': width,
                'height': height,
                'prompt': prompt,
                'submit': submit
            }

def main_page(width:int, height:int, prompt:str, submit:bool):
    if submit:
        with st.spinner('Configuring...'):
            output = replicate.run(
                "stability-ai/sdxl:7762fd07cf82c948538e41f63f77d685e02b063e37e496e96eefd46c929f9bdc",
                input={
                    'width': width,
                    'height': height,
                    'prompt': prompt
                })
            image= output[0]
            with st.container():
                st.image(image, caption='Your image:')


def main():
    data = configure_sidebar()
    main_page(**data)


if __name__ == '__main__':
    main()