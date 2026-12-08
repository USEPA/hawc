import React from "react";
import {createRoot} from "react-dom/client";

import DssToxDetailTable from "./components/DssToxDetailTable";

class DssTox {
    constructor(data) {
        this.data = data;
    }

    renderChemicalDetails(el, showHeader) {
        const root = createRoot(el);
        root.render(<DssToxDetailTable object={this} showHeader={showHeader} />);
    }

    verbose_link() {
        // should be the same as hawc.apps.assessment.DSSTox.verbose_link
        return `<a href=${this.data.dashboard_url}>${this.data.dtxsid}</a>: ${this.data.preferred_name} (CASRN ${this.data.casrn})`;
    }
}

export default DssTox;
