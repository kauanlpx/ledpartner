
from datetime import datetime, timedelta, timezone

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


SCOPES = [
    "https://www.googleapis.com/auth/calendar"
]

CREDENTIALS_FILE = "credentials.json"
TOKEN_FILE = "token.json"

FUSO_HORARIO = "-03:00"


def autenticar_google():

    credenciais = None

    try:

        credenciais = Credentials.from_authorized_user_file(
            TOKEN_FILE,
            SCOPES
        )

    except Exception:

        credenciais = None


    if credenciais:

        if (
            credenciais.expired
            and credenciais.refresh_token
        ):

            credenciais.refresh(
                Request()
            )


    if (
        not credenciais
        or not credenciais.valid
    ):

        fluxo = InstalledAppFlow.from_client_secrets_file(
            CREDENTIALS_FILE,
            SCOPES
        )

        credenciais = fluxo.run_local_server(
            port=0
        )

        with open(
            TOKEN_FILE,
            "w"
        ) as arquivo:

            arquivo.write(
                credenciais.to_json()
            )


    return credenciais


def obter_servico_calendar():

    credenciais = autenticar_google()

    servico = build(
        "calendar",
        "v3",
        credentials=credenciais
    )

    return servico


def montar_dados_evento(
    titulo,
    descricao,
    data,
    horario,
    endereco=None
):

    # ==================================
    # FUSO HORÁRIO DE BRASÍLIA
    # ==================================

    fuso = timezone(
        timedelta(hours=-3)
    )


    # ==================================
    # DATA E HORA
    # ==================================

    inicio = datetime(
        year=data.year,
        month=data.month,
        day=data.day,
        hour=horario.hour,
        minute=horario.minute,
        second=0,
        tzinfo=fuso
    )


    fim = inicio + timedelta(
        hours=1
    )


    # ==================================
    # DEBUG
    # ==================================

    print(
        "----------------------------------"
    )

    print(
        "Google Calendar - Data recebida:",
        data
    )

    print(
        "Google Calendar - Horário recebido:",
        horario
    )

    print(
        "Google Calendar - Início enviado:",
        inicio.isoformat()
    )

    print(
        "Google Calendar - Fim enviado:",
        fim.isoformat()
    )

    print(
        "Google Calendar - Fuso:",
        FUSO_HORARIO
    )

    print(
        "----------------------------------"
    )


    return {

        "summary": titulo,

        "description": descricao,

        "location": endereco or "",

        "start": {

            "dateTime": inicio.isoformat(),

            "timeZone": FUSO_HORARIO

        },

        "end": {

            "dateTime": fim.isoformat(),

            "timeZone": FUSO_HORARIO

        }

    }


def criar_evento_calendar(
    titulo,
    descricao,
    data,
    horario,
    endereco=None
):

    servico = obter_servico_calendar()


    evento = montar_dados_evento(
        titulo=titulo,
        descricao=descricao,
        data=data,
        horario=horario,
        endereco=endereco
    )


    resultado = servico.events().insert(

        calendarId="primary",

        body=evento

    ).execute()


    return resultado


def atualizar_evento_calendar(
    google_event_id,
    titulo,
    descricao,
    data,
    horario,
    endereco=None
):

    servico = obter_servico_calendar()


    evento = montar_dados_evento(
        titulo=titulo,
        descricao=descricao,
        data=data,
        horario=horario,
        endereco=endereco
    )


    resultado = servico.events().update(

        calendarId="primary",

        eventId=google_event_id,

        body=evento

    ).execute()


    return resultado


def excluir_evento_calendar(
    google_event_id
):

    servico = obter_servico_calendar()


    try:

        servico.events().delete(

            calendarId="primary",

            eventId=google_event_id

        ).execute()


        print(
            "Google Calendar: evento excluído:",
            google_event_id
        )


        return True


    except Exception as erro:

        print(
            "Erro ao excluir evento "
            "do Google Calendar:"
        )

        print(erro)

        return False

