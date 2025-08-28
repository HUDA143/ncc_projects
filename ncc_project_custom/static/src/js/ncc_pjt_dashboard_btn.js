/** @odoo-module */
import { ListController } from "@web/views/list/list_controller";
import { registry } from '@web/core/registry';
import { listView } from '@web/views/list/list_view';
import { useBus, useService, useOwnedDialogs } from "@web/core/utils/hooks";
import { jsonrpc } from "@web/core/network/rpc_service";
//var rpc = require("web.rpc");
export class NCCPjtReportController extends ListController {
   setup() {
       super.setup();
       this.rpc = useService("rpc");
   }

    async OnClickNCCPjtUpload() {
    var self = this;
    jsonrpc('/web/dataset/call_kw', {
        model: 'ncc.project.dashboard',
        method: 'get_recruitment_pjt_data',
        args: [],
        kwargs: {},
        }).then(function (result) {
        location.reload();
         return false;
        })
    }
}

registry.category("views").add("recruit_pjt_button_in_tree", {
   ...listView,
   Controller: NCCPjtReportController,
   buttonTemplate: "ncc_pjt_dashboard.ListView.Buttons",
});