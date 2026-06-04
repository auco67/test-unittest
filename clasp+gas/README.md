# clasp + GAS
claspを使用してローカル環境をGASへ反映させる

## 目次

- [GASとは](#01)
- [claspとは](#02)
- [環境構築](#03)
- [サンプルを用意してGASへプッシュする](#04)

<a id="01"></a>

## GASとは

Google Apps Script の略称で、Googleが提供する、JavaScriptベースのクラウド型スクリプト実行環境のこと

<a id="02"></a>

## claspとは

Google Apps Script (GAS) をローカル環境（PC上のエディタ）で開発するためのコマンドラインツール

通常、GASはブラウザ上のWebエディタで記述するが、claspを使うことで、VS Codeなどの使い慣れたエディタでコーディングしたり、GitHubでバージョン管理を行ったりすることが可能になる

<a id="03"></a>

## 環境構築

1. 自分のパソコンに`Node.js`をンストールする

    以下の`Node.js`をインストールする手順を参考にインストールする

    [Node.jsをインストールする](https://qiita.com/sefoo0104/items/0653c935ea4a4db9dc2b)

1. Node.jsがインストールされている環境で`clasp`をインストールする

    - `Node.jp`がインストールされているか確認する
        
        ターミナル上で以下コマンドを実行する

        ```
        PS C:\Users\user\Documents\github\clasp+gas> npm --verion
        ```

        バージョンが表示される

        ```
        11.5.2
        ```

        `11.16.0`バージョンにアップデートする

        ```
        npm install -g npm@11.16.0
        ```

    - npmを初期化する

        ターミナル上で以下コマンドを実行する

        ```
        npm init
        ```

        以下設定する

        ```
        package name: (clasp+gas) clasp_gas
        version: (1.0.0) 
        description: 
        entry point: (index.js) 
        test command: 
        git repository: 
        keywords: 
        author: 
        license: (ISC) 
        type: (commonjs) 
        About to write to C:\Users\user\Documents\github\clasp+gas\package.json:

        {
        "name": "clasp_gas",
        "version": "1.0.0",
        "description": "claspを使用してローカル環境をGASへ反映させる",
        "main": "index.js",
        "scripts": {
            "test": "echo \"Error: no test specified\" && exit 1"
        },
        "author": "",
        "license": "ISC",
        "type": "commonjs"
        }


        Is this OK? (yes) yes
        ```

    - `clasp`をインストールする

        ターミナル上で以下コマンドを実行する

        ```
        PS C:\Users\user\Documents\github\clasp+gas> npm install -g @google/clasp
        ```

        ```
        npm warn deprecated uuid@9.0.1: uuid@10 and below is no longer supported.  For ESM codebases, update to uuid@latest.  For CommonJS codebases, use uuid@11 (but be aware this version will likely be deprecated in 2028).

        changed 262 packages in 16s

        92 packages are looking for funding
        run `npm fund` for details
        ```

1. [Apps Script](https://script.google.com/home/usersettings)で`Google Apps Script API`を`ON`にする

    ![image](imgs/apps-script_api_on.png)

 1. claspにログインする

    ターミナル上で以下コマンドを実行する

    ```
    PS C:\Users\user\Documents\github\clasp+gas> clasp login
    ```

    URLが発行されるのでブラウザにURLを貼り付けてアクセスし、Googleアカウントを選択する

    ![image](imgs/google_login_select_account.png)

    パスワードを入力する

    ![image](imgs/google_login_select_account_password.png)


    `clasp - The Apps Scripts CLI`にログインする

    ![image](imgs/clasp_the-apps-script-cls_login.png)

    `clasp - The Apps Scripts CLI`に権限を承認する

    ![image](imgs/clasp_the-apps-script-cls_apply.png)

1. プロジェクトを作成する

    ターミナル上で以下コマンドを実行する

    ```
    PS C:\Users\user\Documents\github\clasp+gas> clasp create
    ```

    ```
    Created new script: https://script.google.com/d/1koq9cHgk4NDmXDk4flfPXBrqm31pF2rBo5QNQ_vFoAvhTyyGwy5y2rxr/edit
    └─ appsscript.json
    Cloned one file..
    ```

    `clasp+gas`直下に以下ファイルが自動生成される

    ```
    .clasp.json
    appscript.json
    ```

    `https://script.google.com/d/1koq9cHgk4NDmXDk4flfPXBrqm31pF2rBo5QNQ_vFoAvhTyyGwy5y2rxr/edit`へアクセスすると、Apps Scriptが自動生成されている

    ![image](imgs/apps-script_clasp+gas.png)

1. 必要なパッケージをインストールする

    - typescript
    - @types/node
    - @types/google-apps-script

    ターミナル上で以下コマンドを実行する

    ```
    PS C:\Users\user\Documents\github\clasp+gas> npm i -D typescript @types/node @types/google-apps-script
    ```

    `package.json`の中身を確認すると`devDependencies`にパッケージがインストールされているのが確認できる

    ```
    {
        "name": "clasp_gas",
        "version": "1.0.0",
        "description": "claspを使用してローカル環境をGASへ反映させる",
        "license": "ISC",
        "author": "",
        "type": "commonjs",
        "main": "index.js",
        "scripts": {
            "test": "echo \"Error: no test specified\" && exit 1"
        },
        "devDependencies": {
            "@types/google-apps-script": "^2.0.9",
            "@types/node": "^25.9.1",
            "typescript": "^6.0.3"
        }
    }
    ```

1. `typescript`の設定ファイルを初期化する

    ターミナル上で以下コマンドを実行する

    ```
    PS C:\Users\user\Documents\github\clasp+gas> npx tsc --init
    ```

    `clasp+gas`直下に以下ファイルが自動生成される

    ```
    tsconfig.json
    ```

    `tsconfig.json`の中身を変更する

    - `rootDir`：`"./src"`
    - `outDir`：`"./dist"`
    - `module`：`"commonjs"`
    - `target`：`"esnext"`
    - `types`：`["google-apps-script"]`
    - `lib`：`["esnext"]`

    ```
    {
        // Visit https://aka.ms/tsconfig to read more about this file
        "compilerOptions": {
            // File Layout
            "rootDir": "./src",　＊
            "outDir": "./dist",　＊

            // Environment Settings
            // See also https://aka.ms/tsconfig/module
            "module": "commonjs",　＊
            "target": "esnext",　＊
            "types": ["google-apps-script"],　＊
            // For nodejs:
            "lib": ["esnext"],　＊
            // "types": ["node"],
            // and npm install -D @types/node

            // Other Outputs
            "sourceMap": true,
            "declaration": true,
            "declarationMap": true,

            // Stricter Typechecking Options
            "noUncheckedIndexedAccess": true,
            "exactOptionalPropertyTypes": true,

            // Style Options
            // "noImplicitReturns": true,
            // "noImplicitOverride": true,
            // "noUnusedLocals": true,
            // "noUnusedParameters": true,
            // "noFallthroughCasesInSwitch": true,
            // "noPropertyAccessFromIndexSignature": true,

            // Recommended Options
            "strict": true,
            "jsx": "react-jsx",
            "verbatimModuleSyntax": true,
            "isolatedModules": true,
            "noUncheckedSideEffectImports": true,
            "moduleDetection": "force",
            "skipLibCheck": true,
        }
    }
    ```

1. `src`フォルダ、`dist`フォルダを作成しファイルを格納する

    ```
    clasp+gas
    ├─dist
    | └─appsscript.json
    ├─src
    ├─.clasp.json
    └─tsconfig.json
    ```

<a id="04"></a>

### サンプルを用意してGASへプッシュする

1. 試しに`main.ts`を作成する

    `./src/main.ts`

    ```
    const testVar: string = "これはテストです。";
    console.log(testVar)
    ```

1. TypeScriptをコンパイルする

    ターミナル上で以下コマンドを実行する

    ```
    PS C:\Users\user\Documents\github\clasp+gas> npx tsc
    ```

    `dict`フォルダ直下にコンパイルされたファイルが生成される

    ```
    clasp+gas
    ├─dist
    | ├─appsscript.json
    | ├─main.d.ts　＊
    | ├─main.d.ts.map　＊
    | ├─main.js　＊
    | └─main.js.map　＊
    ├─src
    | └─main.ts
    ```

1. GASへプッシュする

    ターミナル上で以下コマンドを実行する

    ```
    PS C:\Users\user\Documents\github\clasp+gas> clasp push
    ```

    正常にGASへプッシュされるつ次の通りレスポンスが返ってくる

    ```
    Pushed 2 files at 17:43:57.
    └─ dist\appsscript.json
    └─ dist\main.js
    ```

1. GASを確認する

    GASを再表示すると`main`が作成されていれば成功！

    ![image](imgs/clasp+gas_main.png)