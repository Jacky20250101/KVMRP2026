$(function(){
    //日期設定
    $('#datetimepicker').datetimepicker({
        format: 'YYYY-MM-DD',
        defaultDate: new Date(),
        locale: moment.locale('zh-tw')
    });

    $.ajax({
        url: "/main/",
        type: "POST",
        data: {"case" : "1"},
        dataType: "json",
        success: function(data){
            var html = "";
            for(var i = 0;i < data.length;i++){
                //html += "<option value='" + data[i].barcode_en + "'>" + data[i].FA_sname + "</option>";
				if(i==0)
					html += "<option selected value='" + data[i].barcode_en + "'>" + data[i].FA_sname + "</option>";
				else
					html += "<option value='" + data[i].barcode_en + "'>" + data[i].FA_sname + "</option>";
				
            }
            $("#sel1").append(html)
        }
    });

    $('#btn1').click(function(){

		$('#PickDate').bootstrapTable('refresh')
		
		$('#tab1-tab').tab('show');
		
    })
	

	$('#btn2').click(function()
	{
        
		$('#PDAData').bootstrapTable('refresh')
		
        $('#tab2-tab').tab('show');
			
    })
});

function showdetail(input,OGA01)
{
	var qtypeValue = "1";
        $('#PickLabel').bootstrapTable('refresh', {
            query:{
					OGA01: OGA01,
					
			}
        });
		$('#tab3-tab').tab('show');
}

window.operateEvents = {
    'click .PickDate_btn' : function(e, value, row, index) {
        $('#PickDate_s').bootstrapTable('refresh',{
            query:{
                OGA01: row.OGA01,
                en: $('#sel1').val(),
            }
        });
        $('#exampleModalLabel').text(row.OGA01+" 明細");
    }
}

function operateFormatter(value, row, index) {
        return [
            '<button type="button" class="PickDate_btn btn btn-primary" data-toggle="modal" data-target="#PickDate_sModal">明細</button>'
            ].join('');
}


document.getElementById('tab2-tab').addEventListener('click', function () {
        var tab2Trigger = new bootstrap.Tab(document.getElementById('tab2-tab'));
        tab2Trigger.show();
    });

document.getElementById('tab1-tab').addEventListener('click', function () {
        var tab1Trigger = new bootstrap.Tab(document.getElementById('tab1-tab'));
        tab1Trigger.show();
    });


$('#PickDate').bootstrapTable({
    columns:[ //欄位設定
        {field:'checkbox', title:'選取', align:'center', width:1, widthUnit:'%', visible:true, checkbox:true},
        {field:'OGA01', title:'出貨單號', align:'left', width:25, widthUnit:'%', visible:true, sortable:true},
        {field:'OGA02', title:'出貨日期', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'OGA04', title:'客戶編號', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'OCC02', title:'客戶名稱', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
		{field:'PICS', title:'出貨標籤數', align:'right', width:15, widthUnit:'%', visible:true, sortable:true},
        {field:'amount', title:'揀貨標籤數', align:'right', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'operate', title:'操作',align:'center',width:10, widthUnit:'%',searchable:false,events : operateEvents,formatter: operateFormatter},
    ],
    classes:'table',
    url: "/Inventory/I00031/pickdata/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    uniqueId:'id', //哪一個欄位是key
    //sortName:'ID', //依照那個欄位排序
    //height : 450,
    pagination : true, //使否要分頁
    clickToSelect: true, //是否啟用點擊選中行
    striped: true, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : false, //设置 true 將禁止多選。

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
    toolbar : "#btnGroup01",//加入按鈕群組
	//var radioValue;
	//var radiogroup = document.getElementsByName('radiogroup');
	//for (var i = 0;i<radiogroup.length;i++){
	//	if(radiogroup[i].type == 'radio' && radiogroup[i].checked)
	//		radioValue = radiogroup[i].value;
	//}
    queryParams: function(params){
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            en: $('#sel1').val(),
            date : $('#date').val(),
		//	radio: radioValue,
        };
        return p;
    },
    onDblClickRow: function(row, $element, field) {
        // 檢查雙擊的是不是OGA01列
        if (field === 'OGA01') 
		{
            $('#PickOGB').bootstrapTable('refresh', {
            query:{
					OGA01: row.OGA01,
					
				}
			});
			$('#tab4-tab').tab('show');
        }
		else if(field === 'OGA02')
		{
			$('#PickLabel').bootstrapTable('refresh', {
            query:{
					OGA01: row.OGA01,
					
				}
			});
			$('#tab3-tab').tab('show');
		}
    },

    /*onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },*/
    pageSize : 10, //一頁顯示幾筆
    pageList : [ 10, 20, 50, 100], //一頁顯示幾筆的選項

    formatRecordsPerPage:function(pageSize) {
        return '&nbsp;&nbsp;每頁顯示' + pageSize + '筆';
    },
    formatShowingRows:function(fromIndex, toIndex, totalSize) {
        //目前第幾頁
        var currentPage = Math.ceil(fromIndex / this.pageSize);
        //總共幾頁
        var totalPageCount = Math.ceil(totalSize / this.pageSize);
        return '第'+currentPage+'頁&nbsp;&nbsp;共'+totalPageCount+'頁';
    }
});

$('#PDAData').bootstrapTable({
    columns:[ //欄位設定
        
        {field:'itf02', title:'出貨單號', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'itf04', title:'調撥單號', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'PN', title:'料號', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
		{field:'ima02', title:'品名', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'packagecode', title:'單位', align:'left', width:6, widthUnit:'%', visible:true, sortable:true},
		{field:'lotno', title:'批號', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
		{field:'pics', title:'件數', align:'center', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'updname', title:'上傳者', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
		{field:'updtime', title:'上傳時間', align:'center', width:10, widthUnit:'%', visible:true, sortable:true},
		{field:'docno', title:'單號末4碼', align:'center', width:10, widthUnit:'%', visible:true, sortable:true},
        
    ],
    classes:'table',
    url: "/Inventory/I00031/pdadata/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    uniqueId:'id', //哪一個欄位是key
    //sortName:'ID', //依照那個欄位排序
    //height : 450,
    pagination : true, //使否要分頁
    clickToSelect: true, //是否啟用點擊選中行
    striped: true, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : false, //设置 true 將禁止多選。

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
	toolbar : "",//加入按鈕群組
	//var radioValue;
	//var radiogroup = document.getElementsByName('radiogroup');
	//for (var i = 0;i<radiogroup.length;i++){
	//	if(radiogroup[i].type == 'radio' && radiogroup[i].checked)
	//		radioValue = radiogroup[i].value;
	//}
    queryParams: function(params){
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            en: $('#sel1').val(),
            date : $('#date').val(),
		//	radio: radioValue,
        };
        return p;
    },

    /*onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },*/
    pageSize : 20, //一頁顯示幾筆
    pageList : [ 10, 20, 50, 100], //一頁顯示幾筆的選項

    formatRecordsPerPage:function(pageSize) {
        return '&nbsp;&nbsp;每頁顯示' + pageSize + '筆';
    },
    formatShowingRows:function(fromIndex, toIndex, totalSize) {
        //目前第幾頁
        var currentPage = Math.ceil(fromIndex / this.pageSize);
        //總共幾頁
        var totalPageCount = Math.ceil(totalSize / this.pageSize);
        return '第'+currentPage+'頁&nbsp;&nbsp;共'+totalPageCount+'頁';
    }
});

$('#PickLabel').bootstrapTable({
    columns:[ //欄位設定
        
        {field:'itf02', title:'出貨單號', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'itf04', title:'調撥單號', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'Barcode', title:'標籤', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
		{field:'beh_no', title:'營運中心', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
		{field:'lotno', title:'批號', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        
    ],
    classes:'table',
    url: "/Inventory/I00031/PickLabel/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    uniqueId:'id', //哪一個欄位是key
    //sortName:'ID', //依照那個欄位排序
    //height : 450,
    pagination : true, //使否要分頁
    clickToSelect: true, //是否啟用點擊選中行
    striped: true, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : false, //设置 true 將禁止多選。

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
	toolbar : "",//加入按鈕群組
	//var radioValue;
	//var radiogroup = document.getElementsByName('radiogroup');
	//for (var i = 0;i<radiogroup.length;i++){
	//	if(radiogroup[i].type == 'radio' && radiogroup[i].checked)
	//		radioValue = radiogroup[i].value;
	//}
    queryParams: function(params){
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            OGA01 :  params.OGA01,
		//	radio: radioValue,
        };
        return p;
    },

    /*onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },*/
    pageSize : 20, //一頁顯示幾筆
    pageList : [ 10, 20, 50, 100], //一頁顯示幾筆的選項

    formatRecordsPerPage:function(pageSize) {
        return '&nbsp;&nbsp;每頁顯示' + pageSize + '筆';
    },
    formatShowingRows:function(fromIndex, toIndex, totalSize) {
        //目前第幾頁
        var currentPage = Math.ceil(fromIndex / this.pageSize);
        //總共幾頁
        var totalPageCount = Math.ceil(totalSize / this.pageSize);
        return '第'+currentPage+'頁&nbsp;&nbsp;共'+totalPageCount+'頁';
    }
});

$('#PickOGB').bootstrapTable({
    columns:[ //欄位設定
        
        {field:'OGB01', title:'出貨單號', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
        {field:'OGB03', title:'項次', align:'center', width:4, widthUnit:'%', visible:true, sortable:true},
        {field:'OGB04', title:'料號', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
		{field:'OGB06', title:'品名', align:'left', width:14, widthUnit:'%', visible:true, sortable:true},
		{field:'OGB092', title:'批號', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
		{field:'OGBUD02', title:'標籤單位', align:'center', width:8, widthUnit:'%', visible:true, sortable:true},
		{field:'OGB912', title:'重量', align:'right', width:8, widthUnit:'%', visible:true, sortable:true},
		{field:'OGBUD08', title:'件數', align:'right', width:8, widthUnit:'%', visible:true, sortable:true},
        
    ],
    classes:'table',
    url: "/Inventory/I00031/PickOGB/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    uniqueId:'id', //哪一個欄位是key
    //sortName:'ID', //依照那個欄位排序
    //height : 450,
    pagination : true, //使否要分頁
    clickToSelect: true, //是否啟用點擊選中行
    striped: true, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : false, //设置 true 將禁止多選。

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
	toolbar : "",//加入按鈕群組
	//var radioValue;
	//var radiogroup = document.getElementsByName('radiogroup');
	//for (var i = 0;i<radiogroup.length;i++){
	//	if(radiogroup[i].type == 'radio' && radiogroup[i].checked)
	//		radioValue = radiogroup[i].value;
	//}
    queryParams: function(params){
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            OGA01 :  params.OGA01,
		//	radio: radioValue,
        };
        return p;
    },

    /*onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },*/
    pageSize : 20, //一頁顯示幾筆
    pageList : [ 10, 20, 50, 100], //一頁顯示幾筆的選項

    formatRecordsPerPage:function(pageSize) {
        return '&nbsp;&nbsp;每頁顯示' + pageSize + '筆';
    },
    formatShowingRows:function(fromIndex, toIndex, totalSize) {
        //目前第幾頁
        var currentPage = Math.ceil(fromIndex / this.pageSize);
        //總共幾頁
        var totalPageCount = Math.ceil(totalSize / this.pageSize);
        return '第'+currentPage+'頁&nbsp;&nbsp;共'+totalPageCount+'頁';
    }
});

$('#PickDate_s').bootstrapTable({
    columns:[ //欄位設定
        //{field:'checkbox', title:'選取', align:'center', width:5, widthUnit:'%', visible:true, checkbox:true},
        {field:'DOC_TYPE', title:'單別', align:'left', width:10, widthUnit:'%', visible:false, sortable:true},
        {field:'DOCNO', title:'單號', align:'left', width:10, widthUnit:'%', visible:false, sortable:true},
        {field:'PR_NO', title:'產品編號', align:'left', width:6, widthUnit:'%', visible:true, sortable:true},
        {field:'PR_NAME', title:'產品名稱', align:'left', width:30, widthUnit:'%', visible:true, sortable:true},
        {field:'amount', title:'數量', align:'right', width:5, widthUnit:'%', visible:true, sortable:true,searchable:false,footerFormatter:get_amount},
        {field:'PR_SIZE', title:'單位', align:'left', width:1, widthUnit:'%', visible:true, sortable:true},
		{field:'lotNo', title:'批號', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
		{field:'PR_OKW', title:'重量', align:'right', width:5, widthUnit:'%', visible:true, sortable:true,searchable:false,footerFormatter:get_PR_OKW},
        {field:'form_code', title:'參考單號', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
    ],
    classes:'table',
    url: "/Inventory/I00031/PickDate_s/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    uniqueId:'id', //哪一個欄位是key
    //sortName:'ID', //依照那個欄位排序
    //height : 450,
    pagination : true, //使否要分頁
    clickToSelect: true, //是否啟用點擊選中行
    striped: true, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : false, //设置 true 將禁止多選。
    showFooter: true,//显示隐藏底部

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
    //toolbar : "#Group_1",//加入按鈕群組

    /*onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },*/
    pageSize : 10, //一頁顯示幾筆
    pageList : [ 10, 20, 50, 100], //一頁顯示幾筆的選項

    formatRecordsPerPage:function(pageSize) {
        return '&nbsp;&nbsp;每頁顯示' + pageSize + '筆';
    },
    formatShowingRows:function(fromIndex, toIndex, totalSize) {
        //目前第幾頁
        var currentPage = Math.ceil(fromIndex / this.pageSize);
        //總共幾頁
        var totalPageCount = Math.ceil(totalSize / this.pageSize);
        return '第'+currentPage+'頁&nbsp;&nbsp;共'+totalPageCount+'頁';
    }
});

function exit(){
    pick = $('#PickDate').bootstrapTable('getAllSelections');
    if(isEmptyObject(pick)){
        if(confirm("出庫確認?")){
            var pickdata = (JSON.stringify($('#PickDate').bootstrapTable('getAllSelections')));

            //console.log(json);
            $.ajax({
                url: "/Inventory/I00031/exit/",
                type: 'POST',
                data: {
                    en : $('#sel1').val(),
                    pickdata : pickdata,
                },
                dataType: 'json',
                //async:false,
                success: function(data) {
                    unWait();
                },
                beforeSend: Wait(), //在完成請求前執行
            });
        }
    }
    else
        alert('請選擇單號');
}

function Wait() {
    $('#waitdata').modal('show');
}

function unWait() {
     $('#waitdata').modal('hide');
     $('#PickDate').bootstrapTable('refresh');
}

function get_amount(data) {
    var sum = 0;
    for (var i=0;i<data.length;i++) {
        sum += parseFloat(data[i].amount);
    }
    return sum.toFixed(2)
};

function get_PR_OKW(data) {
    var sum = 0;
    for (var i=0;i<data.length;i++) {
        sum += parseFloat(data[i].PR_OKW);
    }
    return sum.toFixed(2)
};

function detailFormatter(index, row) {
    var html;
    //console.log(row);
    $.ajax({
        url: "/Inventory/I00031/checkPick/",
        type: 'POST',
        data: {
            OGA01 : row.OGA01,
            en: $('#sel1').val(),
        },
        dataType: 'html',
        async:false,
        success: function(data) {
            html = data;
        },
    });
    return html
}

/*$.ajax({
    url: "ajax.php",
    data: {"uid":"a001","pw":"1234"},
    dataType:"html",
    beforeSend:function(){
        $('#contain').hide();
        $('body').addClass('load');
    },
    complete:function(){
        $('#contain').show();
        $('body').removeClass('load');
    },
    success: function(data) { alert(data); }
});*/
//.load{ background-image:url(images/loading.gif); background-position:50% 50%; background-attachment:fixed; background-repeat:no-repeat; }