*** Settings ***
Library           RequestsLibrary
Library           Process
Suite Setup       Start Game
Suite Teardown    Stop Game

*** Variables ***
${BASE_URL}       http://127.0.0.1:5017

*** Keywords ***
Start Game
    Start Process    uv    run    python    src/web_ui.py    cwd=${CURDIR}/../..    env:PORT=5017    stdout=NONE    stderr=NONE
    Sleep    1s
    Create Session    game    ${BASE_URL}

Stop Game
    Terminate All Processes    kill=True

*** Test Cases ***
Home Page Opens
    ${response}=    GET On Session    game    /
    Should Be Equal As Integers    ${response.status_code}    200
    Should Contain    ${response.text}    Kivi, paperi, sakset

Game Ends With Three Wins And A Two Win Lead
    ${new_game}=    Create Dictionary    mode=easy
    POST On Session    game    /new    json=${new_game}
    FOR    ${move}    IN    s    k    s    p    p    p    s
        ${payload}=    Create Dictionary    move=${move}
        ${response}=    POST On Session    game    /play    json=${payload}
    END
    Should Contain    ${response.text}    "player":4
    Should Contain    ${response.text}    "computer":2
    Should Contain    ${response.text}    "game_over":true
