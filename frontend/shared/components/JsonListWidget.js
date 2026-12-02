function JsonListWidget() {
    let hook = this;

    this.fatalError = function (msg) {
        this.widgetDiv
            .empty()
            .append(
                $("<div/>").html("Error rendering widget: <font color='red'>" + msg + "</font>.")
            );
    };
    /*
                qualified_name = (
                    f"{context['widget']['name']}-{key}-{row_idx if row is not None else 'X'}"
                )
                id_val = f"id_{qualified_name}"
	*/

    // e.g. the Python model name
    this.findSchemaElForName = function (name) {
        return this.schema.find(x => x["name"] == name);
    };

    this.updateConditionalConfigurationInRow = function (rowIdx) {
        // console.log("UPDATING CC IN ROW [" + rowIdx + "]: " + JSON.stringify(this.ccSources));

        for (let prereqFieldName in this.ccSources) {
            let prereqSchemaEl = this.findSchemaElForName(prereqFieldName);
            let prereqId =
                "id_" + this.contextualWidgetName + "-" + prereqSchemaEl.name + "-" + rowIdx;
            let prereqEl = $("#" + prereqId);
            let prereqVal = prereqEl.val();
            // console.log("\t[" + prereqFieldName + "] == [" + prereqVal + "]");

            for (let i = 0; i < this.ccSources[prereqFieldName].length; i++) {
                let dependentFieldName = this.ccSources[prereqFieldName][i];
                // console.log("\twhat to do re: [" + dependentFieldName + "]");
                let dependentSchemaEl = this.findSchemaElForName(dependentFieldName);

                let branchingConfig =
                    dependentSchemaEl["conditional_configuration"]["if_prereq_equals"];
                let cfgToUse = null;
                for (let branchingKey in branchingConfig) {
                    // console.log("\t\tcompare [" + prereqVal + "] against [" + branchingKey + "]");
                    if (prereqVal == branchingKey) {
                        cfgToUse = branchingConfig[branchingKey];
                        break;
                    }
                }
                cfgToUse =
                    cfgToUse || dependentSchemaEl["conditional_configuration"]["default_cfg"];
                // console.log("\t\tFINAL CHOICE: " + JSON.stringify(cfgToUse));

                let dependentId =
                    "id_" + this.contextualWidgetName + "-" + dependentSchemaEl.name + "-" + rowIdx;
                let dependentEl = $("#" + dependentId);
                let currentlyEnteredVal = dependentEl.val();
                // console.log("\t\tcurrently showing [" + currentlyEnteredVal + "]");

                let parentCell = dependentEl.parents(".field-cell");
                dependentEl.remove();

                let clonedCfg = JSON.parse(JSON.stringify(cfgToUse));
                clonedCfg["name"] = dependentFieldName;
                parentCell.append(hook.renderInputWidget(clonedCfg, currentlyEnteredVal, rowIdx));
            }
        }
    };

    this.renderInputWidget = function (schemaEl, val, rowIdx) {
        let widget = null;

        let qualifiedName = this.contextualWidgetName + "-" + schemaEl.name + "-" + rowIdx;
        let idVal = "id_" + qualifiedName;

        if (schemaEl.type == "str") {
            if ("choices" in schemaEl) {
                widget = $("<select/>")
                    .addClass("select custom-select")
                    .attr("id", idVal)
                    .attr("name", qualifiedName);

                for (let i = 0; i < schemaEl.choices.length; i++) {
                    let choice = schemaEl.choices[i];
                    let opt = $("<option/>").val(choice.val).html(choice.label).appendTo(widget);

                    if (choice.val == val) {
                        opt.attr("selected", "");
                    }
                }
            } else {
                widget = $("<input/>")
                    .attr("type", "text")
                    .addClass("textinput form-control")
                    .attr("id", idVal)
                    .attr("name", qualifiedName)
                    .val(val);
            }
        } else if (schemaEl.type == "int" || schemaEl.type == "float") {
            widget = $("<input/>")
                .attr("type", "number")
                .addClass("textinput form-control")
                .attr("id", idVal)
                .attr("name", qualifiedName)
                .val(val);
        } else if (schemaEl.type == "object") {
            widget = $("<input/>")
                .attr("type", "text")
                .addClass("textinput form-control")
                .attr("id", idVal)
                .attr("name", qualifiedName)
                .val(val);
        }

        if (widget == null) {
            widget = $("<div/>").html("NO WIDGET FOR '" + val + "' (" + schemaEl.type + ")");
        }

        // drive conditional stuff
        if (schemaEl.name in this.ccSources) {
            widget.change(function () {
                let rowIdx = $(this).parents(".data-row").index(".data-row");
                hook.updateConditionalConfigurationInRow(rowIdx);
                return false;
            });
        }

        return widget;
    };

    /*
     *
     * delete a row and reorder any others as necessary
     *
     */
    this.deleteRowAtIndex = function (rowIdx) {
        // remove the row you clicked on...
        this.widgetDiv.find(".data-row:eq(" + rowIdx + ")").remove();

        // input types/attributes to update when a row is deleted...
        let fixers = [
            ["label", "for"],
            ["input,select", "id"],
            ["input,select", "name"],
        ];

        // and reset the indices for any row that needs it
        setTimeout(function () {
            let newIdx = 0;
            hook.widgetDiv.find(".data-row").each(function () {
                let firstCellInRow = $(this).find(".field-cell:eq(0)");
                let cellName = firstCellInRow.find("input,select").attr("name");

                let lastDashIdx = cellName.lastIndexOf("-");
                let currIdx = Number(cellName.substring(lastDashIdx + 1));

                if (currIdx != newIdx) {
                    $(this)
                        .find(".field-cell")
                        .each(function () {
                            let cell = $(this);

                            for (let i = 0; i < fixers.length; i++) {
                                let fixer = fixers[i];
                                let selectorToFix = fixer[0];
                                let attribToFix = fixer[1];

                                let domEl = cell.find(selectorToFix);

                                if (domEl.length == 1) {
                                    let currAttribVal = domEl.attr(attribToFix);
                                    let finalDashIdx = currAttribVal.lastIndexOf("-");
                                    let correctedVal =
                                        currAttribVal.substring(0, finalDashIdx + 1) + newIdx;

                                    domEl.attr(attribToFix, correctedVal);
                                }
                            }
                        });
                }
                newIdx++;
            });
        }, 25);
    };

    this.renderTableRow = function (editable, dataForRow, dataRowIdx) {
        let tableRow = $("<tr/>").addClass("data-row");

        for (let schemaIdx = 0; schemaIdx < this.schema.length; schemaIdx++) {
            let schemaEl = this.schema[schemaIdx];

            let tableCell = $("<td/>").addClass("field-cell").appendTo(tableRow);

            let rawDataVal = dataForRow !== undefined ? dataForRow[schemaEl["name"]] : "";
            let readableDataVal = rawDataVal;
            if ("choices" in schemaEl) {
                let matchingChoice = schemaEl["choices"].find(x => x["val"] == rawDataVal);
                if (matchingChoice !== undefined) {
                    readableDataVal = matchingChoice["label"];
                }
            }

            if (!editable) {
                tableCell.html(readableDataVal);
            } else {
                tableCell.append(this.renderInputWidget(schemaEl, rawDataVal, dataRowIdx));
            }
        }

        let deleteCell = $("<td/>").appendTo(tableRow);

        let btn = $("<button/>").addClass("btn btn-sm btn-danger").appendTo(deleteCell);
        $("<i/>").addClass("fa fa-trash").attr("aria-hidden", "true").appendTo(btn);
        btn.click(function () {
            let rowIdx = $(this).parents(".data-row").index(".data-row");
            hook.deleteRowAtIndex(rowIdx);
            return false;
        });

        if (Object.keys(this.ccSources).length > 0) {
            setTimeout(function () {
                hook.updateConditionalConfigurationInRow(dataRowIdx);
            }, 25);
        }

        return tableRow;
    };

    this.renderUiAsTable = function (editable) {
        /*
        console.log("RENDER SCHEMA:");
        console.log(this.schema);
        console.log("DATA:");
        console.log(this.data);
		*/

        let hook = this;
        this.widgetDiv.empty();

        let table = $("<table/>").appendTo(this.widgetDiv);

        // column headers
        let headerRow = $("<tr/>").addClass("header-row").appendTo(table);
        for (let i = 0; i < this.schema.length; i++) {
            let schemaEl = this.schema[i];

            let columnTitle = "label" in schemaEl ? schemaEl["label"] : schemaEl["name"]; // label should always be set, but just in case
            $("<th/>").html(columnTitle).appendTo(headerRow);
        }
        $("<th/>").html("&nbsp;").appendTo(headerRow); // control row - for e.g. delete button

        // data rows...where do we get this from?
        // TODO -- min/max validators? maxlength validator? etc.

        // console.log("RENDER DATA (" + this.data.length + ")");
        for (let dataRowIdx = 0; dataRowIdx < this.data.length; dataRowIdx++) {
            // console.log("loop...");
            let dataEl = this.data[dataRowIdx];

            table.append(this.renderTableRow(editable, dataEl, dataRowIdx));
            /*
			let tableRow = $("<tr/>").appendTo(table);

			for (let schemaIdx = 0 ; schemaIdx < this.schema.length ; schemaIdx++) {
				let schemaEl = this.schema[schemaIdx];

				// schemaEl["name"]; // label should always be set, but just in case
				// $("<th/>").html(columnTitle).appendTo(headerRow);
				let tableCell = $("<td/>").appendTo(tableRow);

				let rawDataVal = dataEl[schemaEl["name"]]
				let readableDataVal = "choices" in schemaEl ? schemaEl["choices"].find((x) => x["val"] == rawDataVal)["label"] : rawDataVal;

				if (!editable) {
					tableCell.html(readableDataVal);
				} else {
					tableCell.append(this.renderInputWidget(schemaEl, rawDataVal, dataRowIdx));
				}
			}

			$("<td/>").html("DELETE").appendTo(tableRow);
			*/
        }

        // add new element button
        // <button id="husbandry-create" class="btn btn-sm btn-primary float-right" hx-get="/animal-bioassay/husbandry/5/create/" hx-target=".husbandry-edit-row.create-row" hx-swap="outerHTML"><i class="fa fa-plus fa-fw"></i>&nbsp;Add Row</button>
        let btnDiv = $("<div/>").appendTo(this.widgetDiv);
        let btn = $("<button/>")
            .addClass("btn btn-sm btn-primary")
            .html("&nbsp; Add Row")
            .appendTo(btnDiv);
        $("<i/>").addClass("fa fa-plus fa-fw").prependTo(btn);
        btn.click(function () {
            table.append(
                hook.renderTableRow(editable, undefined, table.find("tr.data-row").length)
            );
            return false;
        });
    };

    this.probeForConditionalConfiguration = function () {
        // check the schema for conditional_configuration directives...

        // keys are source fields that change, and values is a list of dependent fields that need updating...
        this.ccSources = {};
        for (let schemaIdx = 0; schemaIdx < this.schema.length; schemaIdx++) {
            let schemaEl = this.schema[schemaIdx];

            if ("conditional_configuration" in schemaEl) {
                let cc = schemaEl["conditional_configuration"];
                if (!(cc.dependent_on in this.ccSources)) {
                    this.ccSources[cc.dependent_on] = [schemaEl.name];
                } else {
                    this.ccSources[cc.dependent_on].push(schemaEl.name);
                }
            }
        }
    };

    this._initWidgetInDiv = function (widgetDiv, prefix) {
        this.prefix = prefix;
        this.widgetDiv = widgetDiv;
        this.schema = JSON.parse(widgetDiv.attr("data-schema"));
        this.renderStyle = widgetDiv.attr("data-render-style");
        this.data = JSON.parse(widgetDiv.attr("data-preload"));
        this.contextualWidgetName = widgetDiv.attr("data-contextual-widget-name");

        this.probeForConditionalConfiguration();

        if (this.renderStyle == "table") {
            this.renderUiAsTable(true); //only currently supported style
        } else {
            this.fatalError("Unsupported rendering style '" + this.renderStyle + "'");
        }

        /*
		let hook = this;
		this.widgetDiv.find("button").click(function() {
			hook.addRow();
			return false;
		});

		this.widgetDiv.find(".data-row, .template-row").each(function() {
			let dataRow = $(this);
			let controlCell = dataRow.find(".control-cell");
			let deleteBtn = $("<button/>").html("Delete").appendTo(controlCell);

			deleteBtn.click(function() {
				hook.onDeleteRowButtonClicked($(this));
				return false;
			});

			if (!dataRow.hasClass("template-row")) {
				hook.setDependentVisibilityForRow(dataRow);
			}
		});
		*/
    };

    /*
	this.setDependentVisibilityForRow = function(row) {
		// find the elements in the schema that only show in certain scenarios
		let showHideHelper = function(pfw, cfw, v) {
			if (pfw.find("input,select").val() == v) {
				cfw.removeClass("hidden");
			} else {
				cfw.addClass("hidden");
				cfw.find("input,select").val("");
			}
		};


		for (let i = 0 ; i < this.schema.length ; i++) {
			let fieldDef = this.schema[i];
			if (fieldDef["only_show_if"] !== undefined) {
				let childFieldWrapper = row.find("[data-for-field-name='" + fieldDef["name"] + "']");
				let parentFieldWrapper = row.find("[data-for-field-name='" + fieldDef["only_show_if"]["field"] + "']");

				parentFieldWrapper.change(function() {
					showHideHelper(parentFieldWrapper, childFieldWrapper, fieldDef["only_show_if"]["val"]);
				});
				showHideHelper(parentFieldWrapper, childFieldWrapper, fieldDef["only_show_if"]["val"]);
			}
		}
	};
	*/

    /*
	this.onDeleteRowButtonClicked = function(clickedButton) {
		let rowIdx = $(clickedButton).parents(".data-row").index(".data-row");
		this.deleteRowAtIndex(rowIdx);
	};
	*/

    /*
     *
     * delete a row and reorder any others as necessary
     *
     */
    /*
	this.deleteRowAtIndex = function(rowIdx) {
		// remove the row you clicked on...
		this.widgetDiv.find(".data-row:eq(" + rowIdx + ")").remove();

		let hook = this;

		// input types/attributes to update when a row is deleted...
		let fixers = [
			[ "label", "for" ],
			[ "input,select", "id" ],
			[ "input,select", "name" ],
		];
		
		// and reset the indices for any row that needs it
		setTimeout(function() {
			let newIdx = 0;
			hook.widgetDiv.find(".data-row").each(function() {
				let firstCellInRow = $(this).find(".field-cell:eq(0)");
				let cellName = firstCellInRow.find("input,select").attr("name");

				let lastDashIdx = cellName.lastIndexOf("-");
				let currIdx = Number(cellName.substring(lastDashIdx+1));
				let val = firstCellInRow.find("input").val();
				if (currIdx != newIdx) {
					$(this).find(".field-cell").each(function() {
						let cell = $(this);

						for (let i = 0 ; i < fixers.length ; i++) {
							let fixer = fixers[i];
							let selectorToFix = fixer[0];
							let attribToFix = fixer[1];

							let domEl = cell.find(selectorToFix);
							let currAttribVal = domEl.attr(attribToFix);
							let finalDashIdx = currAttribVal.lastIndexOf("-");
							let correctedVal = currAttribVal.substring(0, finalDashIdx+1) + newIdx;
							domEl.attr(attribToFix, correctedVal);
						}
					});
				}
				newIdx++;
			});
		}, 25);
	};
	*/

    /*
     *
     * add UI/listeners for the new row
     *
     */
    /*
	this.addRow = function() {
		let numElements = this.widgetDiv.find(".data-row").length;

		let fixers = [
			[ "label", "for" ],
			[ "input,select", "id" ],
			[ "input,select", "name" ],
		];

		let newRow = this.widgetDiv.find(".template-row:eq(0)").clone().addClass("data-row").removeClass("template-row");

		// set up delete btn
		let hook = this;
		newRow.find(".control-cell button").click(function() {
			hook.onDeleteRowButtonClicked($(this));
			return false;
		});

		newRow.find(".field-cell").each(function() {
			let cell = $(this);

			for (let i = 0 ; i < fixers.length ; i++) {
				let fixer = fixers[i];
				let selectorToFix = fixer[0];
				let attribToFix = fixer[1];

				let domEl = cell.find(selectorToFix);
				if (selectorToFix != "label") {
					domEl.val(""); // wipe the input
				}
				let currAttribVal = domEl.attr(attribToFix);
				let finalDashIdx = currAttribVal.lastIndexOf("-");
				let correctedVal = currAttribVal.substring(0, finalDashIdx+1) + numElements;
				domEl.attr(attribToFix, correctedVal);
			}
		});

		this.setDependentVisibilityForRow(newRow);

//<div class="data-row">
//	<div class="field-cell">
//		<label for="id_testdesign-1-concentrations_tested-value-0">value: </label>
//		<input type="number" id="id_testdesign-1-concentrations_tested-value-0" name="testdesign-1-concentrations_tested-value-0" value="0.9">
//	</div>
//	<div class="field-cell">
//		<label for="id_testdesign-1-concentrations_tested-units-0">units: </label>
//		<select id="id_testdesign-1-concentrations_tested-units-0" name="testdesign-1-concentrations_tested-units-0">
//			<option value="OTH">other</option>
//		</select>
//	</div>
//	<div class="field-cell">
//		<label for="id_testdesign-1-concentrations_tested-units_other-0">units_other: </label>
//		<input type="text" id="id_testdesign-1-concentrations_tested-units_other-0" name="testdesign-1-concentrations_tested-units_other-0" value="">
//	</div>
//	<div class="control-cell">
//		<button>Delete</button>
//	</div>
//</div>

		newRow.insertBefore(this.widgetDiv.find(".control-row"));
	};
	*/

    this.initializeWidgetUi = function (fieldPrefix) {
        let widgetDiv = $("div.hawc-json-list-widget[data-prefix='" + fieldPrefix + "']");
        this._initWidgetInDiv(widgetDiv, fieldPrefix);
    };
}

export default {
    widget_class: JsonListWidget,
};
