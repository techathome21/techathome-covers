# Tech@Home Covers

Home Assistant custom integration for automatic, event-driven cover monitoring by native labels, areas, and floors.

**Version:** 1.0.1 · **State:** Stable · **Declared minimum:** Home Assistant 2026.11.0 · **License:** MIT

## Português

### Apresentação e funcionalidades

Tech@Home Covers descobre entidades `cover` com a etiqueta nativa `Cover` e cria resumos globais, por área e por piso. A integração monitoriza os estados `open`, `closed`, `opening` e `closing`, indisponibilidades e posições conhecidas. Reage a alterações de estado, posição e registos, sem polling e sem enviar comandos aos estores.

Principais funcionalidades:

- agregação global, por área e por piso nativo;
- descoberta e atualização dinâmica de entidades, dispositivos, áreas, pisos e etiquetas;
- estados mutuamente exclusivos, sem dupla contagem durante o movimento;
- posição média calculada apenas a partir de posições numéricas válidas de entidades disponíveis;
- diagnósticos de disponibilidade, posição conhecida e entidades sem área ou piso;
- IDs persistentes baseados nos IDs nativos de áreas e pisos;
- integração automática opcional com o Tech@Home Home Card V0.2.4.

### Instalação através do HACS

1. No HACS, abra **Repositórios personalizados**.
2. Introduza `https://github.com/techathome21/techathome-covers` e selecione **Integration**.
3. Instale **Tech@Home Covers** e reinicie o Home Assistant.
4. Aceda a **Definições → Dispositivos e Serviços → Adicionar integração** e selecione **Tech@Home Covers**.

O repositório inclui metadados HACS e é validado estruturalmente pelo workflow HACS, mas não pertence ao catálogo oficial HACS. A instalação desta release como repositório personalizado permanece por confirmar num Home Assistant real no LAB.

### Instalação manual, atualização e rollback

Copie `custom_components/techathome_covers` para `/config/custom_components/techathome_covers`, reinicie o Home Assistant e adicione a integração através da interface. Para atualizar, crie primeiro uma cópia de segurança, substitua a pasta e reinicie o Core. Para rollback, restaure a pasta anterior e reinicie. Não existe configuração YAML.

### Configuração

Crie ou reutilize a etiqueta `Cover` e aplique-a diretamente às entidades `cover` a monitorizar. A comparação do nome da etiqueta não distingue maiúsculas de minúsculas. Não etiquete simultaneamente um grupo e os respetivos membros. A área definida na entidade tem precedência sobre a área do dispositivo; associe as áreas aos pisos nativos do Home Assistant para obter a agregação por piso. Todas as classes de dispositivo `cover` são elegíveis.

As alterações a entidades, dispositivos, áreas, pisos e etiquetas são descobertas dinamicamente. Uma área anteriormente descoberta pode manter contadores a zero depois de perder todos os estores. Pisos nativos são representados mesmo quando vazios. Quando uma área ou piso é eliminado, a limpeza limita-se a entidades pertencentes à integração e a dispositivos virtuais exclusivamente pertencentes à integração, vazios, sem ligações nem dependentes.

### Estados, posições e indisponibilidades

Cada entidade contribui para exatamente um estado: `open`, `closed`, `opening`, `closing` ou `unavailable`. Estados desconhecidos são tratados como indisponíveis. O indicador binário `open` fica ativo apenas quando pelo menos um estore reporta `open`; movimento sem um estado `open` não ativa esse indicador.

`position_average` usa `current_position` apenas quando é um número finito entre 0 e 100 e a entidade está disponível. Posições desconhecidas ou inválidas são excluídas e nunca inferidas a partir do estado. `0` representa fechado e `100` aberto. `position_known` indica quantas posições válidas entraram no cálculo.

### Contrato de sensores e atributos

Âmbitos e Entity IDs:

```text
sensor.techathome_covers_<metric>
sensor.techathome_covers_area_<area_id>_<metric>
sensor.techathome_covers_floor_<floor_id>_<metric>
binary_sensor.techathome_covers_open
binary_sensor.techathome_covers_area_<area_id>_open
binary_sensor.techathome_covers_floor_<floor_id>_open
```

Métricas por âmbito: `total`, `open`, `closed`, `opening`, `closing`, `unavailable`, `position_average` e `status`. O âmbito global acrescenta `no_area`, `no_floor`, `position_known` e `availability_percentage`. Os estados textuais de `status` permanecem em português.

Todas as entidades expõem `scope`, `area_id`, `area_name`, `floor_id` e `floor_name`, quando aplicável. Os IDs nativos persistem perante alterações de nome; os nomes servem apenas para apresentação.

### Tech@Home Home Card

No Home Card V0.2.4, ative `covers_auto: true`. Selecione âmbitos globais, de piso ou de áreas distintas. O cartão apresenta aberturas, movimento, indisponibilidades e oculta indicadores quando o total é zero. A configuração manual continua disponível e tem precedência quando definida. Consulte a documentação do Home Card para as regras completas de seleção e navegação.

### Diagnóstico e limitações conhecidas

Confirme a etiqueta diretamente nas entidades, a área efetiva e a associação ao piso. Consulte `unavailable`, `no_area`, `no_floor`, `position_known` e `availability_percentage`, e procure `techathome_covers` nos registos do Home Assistant. Após uma alteração estrutural inesperada, recarregue a integração.

A instalação real através do HACS, os testes completos dentro do Home Assistant, o ciclo completo de todas as classes de estore, reinícios, conflitos de coexistência e instalações de maior dimensão não foram todos verificados de forma independente. Consulte [CHANGELOG.md](CHANGELOG.md), [RELEASE_NOTES.md](RELEASE_NOTES.md) e [LAB_VALIDATION_1.0.0.md](LAB_VALIDATION_1.0.0.md).

### Licença

Tech@Home Covers é distribuído sob a [licença MIT](LICENSE).

## English

### Overview and features

Tech@Home Covers discovers `cover` entities carrying the native `Cover` label and creates global, per-area, and per-floor summaries. It monitors `open`, `closed`, `opening`, and `closing` states, availability, and known positions. Updates are event-driven and the integration never sends commands to source covers.

Key features:

- global, native-area, and native-floor aggregation;
- dynamic entity, device, area, floor, and label discovery;
- mutually exclusive states with no movement double counting;
- average position from valid, known positions of available covers only;
- availability, known-position, no-area, and no-floor diagnostics;
- persistent IDs based on native area and floor IDs;
- optional automatic integration with Tech@Home Home Card V0.2.4.

### HACS installation

1. In HACS, open **Custom repositories**.
2. Enter `https://github.com/techathome21/techathome-covers` and select **Integration**.
3. Install **Tech@Home Covers** and restart Home Assistant.
4. Go to **Settings → Devices & services → Add integration** and select **Tech@Home Covers**.

The repository includes HACS metadata and is structurally validated by the HACS workflow, but it is not part of the default HACS catalog. Installing this release as a custom repository on a real Home Assistant instance remains a LAB verification step.

### Manual installation, update, and rollback

Copy `custom_components/techathome_covers` to `/config/custom_components/techathome_covers`, restart Home Assistant, and add the integration in the UI. Before updating, create a backup, replace the directory, and restart Core. To roll back, restore the previous directory and restart. There is no YAML configuration.

### Configuration

Create or reuse the `Cover` label and apply it directly to the `cover` entities to monitor. Label-name matching is case-insensitive. Do not label both a group and its members. An entity area overrides its device area; associate native areas with native floors to enable floor aggregation. All cover device classes are eligible.

Entity, device, area, floor, and label changes are discovered dynamically. A previously discovered area may retain zero counters after losing all covers. Native floors are represented even when empty. When a native area or floor is deleted, cleanup is limited to integration-owned entities and exclusively owned, empty virtual devices without connections or dependants.

### States, positions, and availability

Each entity contributes to exactly one state: `open`, `closed`, `opening`, `closing`, or `unavailable`. Unknown states count as unavailable. The `open` binary sensor is on only when at least one cover reports `open`; movement alone does not turn it on.

`position_average` uses `current_position` only when it is a finite number from 0 to 100 and the entity is available. Unknown or invalid positions are excluded and never inferred from state. `0` is closed and `100` is open. `position_known` reports how many valid positions contributed to the average.

### Sensor and attribute contract

Scopes and Entity IDs:

```text
sensor.techathome_covers_<metric>
sensor.techathome_covers_area_<area_id>_<metric>
sensor.techathome_covers_floor_<floor_id>_<metric>
binary_sensor.techathome_covers_open
binary_sensor.techathome_covers_area_<area_id>_open
binary_sensor.techathome_covers_floor_<floor_id>_open
```

Per-scope metrics are `total`, `open`, `closed`, `opening`, `closing`, `unavailable`, `position_average`, and `status`. Global diagnostics add `no_area`, `no_floor`, `position_known`, and `availability_percentage`. Textual `status` values remain Portuguese.

Entities expose `scope`, `area_id`, `area_name`, `floor_id`, and `floor_name` where applicable. Native IDs persist across renames; names are presentation metadata only.

### Tech@Home Home Card

Enable `covers_auto: true` in Home Card V0.2.4. Select global, floor, or distinct area scopes. The card presents open covers, movement, and availability, and hides indicators when the total is zero. Manual configuration remains available and takes precedence when set. See the Home Card documentation for complete scope-selection and navigation rules.

### Diagnostics and known limitations

Verify the label directly on entities, the effective area, and floor assignment. Inspect `unavailable`, `no_area`, `no_floor`, `position_known`, and `availability_percentage`, and search Home Assistant logs for `techathome_covers`. Reload the integration after an unexpected structural change.

Real HACS installation, full Home Assistant integration tests, complete cycles for every cover class, restart behavior, coexistence edge cases, and larger installations have not all been independently verified. See [CHANGELOG.md](CHANGELOG.md), [RELEASE_NOTES.md](RELEASE_NOTES.md), and [LAB_VALIDATION_1.0.0.md](LAB_VALIDATION_1.0.0.md).

### License

Tech@Home Covers is distributed under the [MIT License](LICENSE).
