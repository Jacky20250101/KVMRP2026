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
    })
});

function cellStyle(value, row, index) {
    if (value == "Y"){
        return {classes:"text-danger"}
    }
    return{classes:""}
}

function cellStyle_OGAUD02(value, row, index) {
    switch(value){
        case '已出庫C':
            return {classes:"bg-danger text-white"}
        case '已印表Y':
            return {classes:"bg-warning text-white"}
        case '已確認T':
            return {classes:"bg-info text-white"}
        default:
            return{classes:"bg-success text-white"}
    }
}
$('#btn2').click(function()
{
	$('#tab2-tab').tab('show');
	$('#PickData').bootstrapTable('refresh')
})

$('#btn3').click(function()
{
	$('#tab3-tab').tab('show');
	$('#ShipData').bootstrapTable('refresh')
})

$('#btn1').click(function()
{
	$('#tab1-tab').tab('show');
	$('#PickDate').bootstrapTable('refresh')
})

$('#PickDate').bootstrapTable({
    columns:[ //欄位設定
        {field:'checkbox', title:'選取', align:'center', width:1, widthUnit:'%', visible:true, checkbox:true},
        {field:'OGA01', title:'出貨單號', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
        {field:'OGA02', title:'出貨日', align:'left', width:9, widthUnit:'%', visible:true, sortable:true},
        {field:'TA_OCC017', title:'配貨順位', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
        {field:'OGA04', title:'客戶', align:'left', width:7, widthUnit:'%', visible:true, sortable:true},
        {field:'OCC04_DESC', title:'客戶名稱', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'OGAUD03_DESC', title:'運送1', align:'left', width:7, widthUnit:'%', visible:true, sortable:true},
        {field:'OGAUD04_DESC', title:'運送2', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
        {field:'TA_OGA007_DESC', title:'運送者3', align:'left', width:10, widthUnit:'%', visible:false, sortable:true},
		{field:'TA_OGA015', title:'車趟', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
        {field:'OGB915', title:'數量', align:'right', width:10, widthUnit:'%', visible:true, sortable:true,searchable:false},
        {field:'OGAUD02', title:'狀態', align:'left', width:10, widthUnit:'%', visible:true, sortable:true, cellStyle:cellStyle_OGAUD02},
        {field:'OGAPOST', title:'過帳', align:'left', width:5, widthUnit:'%', visible:true, sortable:true, cellStyle:cellStyle},
        {field:'TA_OCC012', title:'聯絡市', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'OGA42', title:'轉運', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
		{field:'OGA43_DESC', title:'分類', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'OCC14_DESC', title:'業務', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
        {field:'OGAORIU', title:'制單', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
    ],
    classes:'table',
    url: "/Sell/S0001/ToDoList/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    //uniqueId:'id', //哪一個欄位是key
    //sortName:'ID', //依照那個欄位排序
    //height : 450,
    pagination : true, //使否要分頁
    clickToSelect: true, //是否啟用點擊選中行
    //striped: true, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : false, //设置 true 將禁止多選。
    storReset : true,

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
    toolbar : "#btnGroup01",//加入按鈕群組
    queryParams: function(params){
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            en: $('#sel1').val(),
            date : $('#date').val(),
            status : $('#status').val(),
        };
        return p;
    },

    /*onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },*/
    pageSize : 20, //一頁顯示幾筆
    pageList : [ 10, 20, 30, 50], //一頁顯示幾筆的選項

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


$('#PickData').bootstrapTable({
    columns:[ //欄位設定
        
        {field:'OGAUD03_DESC', title:'運送者1', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
		{field:'OGAUD04_DESC', title:'運送者2', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
        {field:'OGA47', title:'車號', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
        {field:'TA_OGA015', title:'車趟', align:'center', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'C10001', title:'金豐盛食品', align:'center', width:5, widthUnit:'%', visible:true, sortable:true},
        {field:'C10119', title:'永康件數', align:'center', width:5, widthUnit:'%', visible:true, sortable:true},
        {field:'A40567', title:'FS件數', align:'center', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'C10021', title:'湖口件數', align:'center', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'C20003', title:'東峰', align:'center', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'C10023', title:'調理廠', align:'center', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'C10124', title:'待配貨件數', align:'center', width:5, widthUnit:'%', visible:true, sortable:true,
			cellStyle: function () {
                return {css: {"color": "darkred"}};
            }
        },
		{field:'OGBTOT', title:'總件數', align:'center', width:5, widthUnit:'%', visible:true, sortable:true},
        
    ],
    classes:'table',
    url: "/Sell/S0001/PickDate/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    //uniqueId:'id', //哪一個欄位是key
    //sortName:'ID', //依照那個欄位排序
    //height : 450,
    pagination : true, //使否要分頁
    clickToSelect: true, //是否啟用點擊選中行
    //striped: true, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : false, //设置 true 將禁止多選。
    storReset : true,

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
    toolbar : "",//加入按鈕群組
    queryParams: function(params){
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            en: $('#sel1').val(),
            date : $('#date').val(),
            status : $('#status').val(),
        };
        return p;
    },

    /*onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },*/
    pageSize : 50, //一頁顯示幾筆
    pageList : [  20, 30, 50,100], //一頁顯示幾筆的選項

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

$('#ShipData').bootstrapTable({
    columns:[ //欄位設定
        {field:'OGAUD03_DESC', title:'運送者1', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
		{field:'OGAUD04_DESC', title:'運送者2', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
        {field:'OGA47', title:'車號', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
        {field:'TA_OGA015', title:'車趟', align:'center', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'C10001', title:'金豐盛食品', align:'center', width:5, widthUnit:'%', visible:true, sortable:true},
        {field:'C10119', title:'永康件數', align:'center', width:5, widthUnit:'%', visible:true, sortable:true},
        {field:'A40567', title:'FS件數', align:'center', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'C10021', title:'湖口件數', align:'center', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'C20003', title:'東峰', align:'center', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'C10023', title:'調理廠', align:'center', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'C10124', title:'待配貨件數', align:'center', width:5, widthUnit:'%', visible:true, sortable:true,
			cellStyle: function () {
                return {css: {"color": "darkred"}};
            }
        },
		{field:'OGBTOT', title:'總件數', align:'center', width:5, widthUnit:'%', visible:true, sortable:true},
    ],
    classes:'table',
    url: "/Sell/S0001/ShipList/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    //uniqueId:'id', //哪一個欄位是key
    //sortName:'ID', //依照那個欄位排序
    //height : 450,
    pagination : true, //使否要分頁
    clickToSelect: true, //是否啟用點擊選中行
    //striped: true, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : false, //设置 true 將禁止多選。
    storReset : true,

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
    toolbar : "",//加入按鈕群組
    queryParams: function(params){
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            en: $('#sel1').val(),
            date : $('#date').val(),
            status : $('#status').val(),
        };
        return p;
    },

    /*onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },*/
    pageSize : 50, //一頁顯示幾筆
    pageList : [  20, 30, 50,100], //一頁顯示幾筆的選項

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

function pickOk(){
    pick = $('#PickDate').bootstrapTable('getAllSelections');
    if(isEmptyObject(pick)){
        if(confirm("單據確認?")){
            var pickdata = (JSON.stringify($('#PickDate').bootstrapTable('getAllSelections')));

            //console.log(json);
            $.ajax({
                url: "/Sell/S0001/pickOk/",
                type: 'POST',
                data: {
                    pickdata : pickdata,
                },
                dataType: 'json',
                //async:false,
                success: function(data) {
                    $('#PickDate').bootstrapTable('refresh')
                },
            });
        }
    }
    else
        alert('請選擇單號');
}

function pickDownload(){
    pick = $('#PickDate').bootstrapTable('getAllSelections');
    if(isEmptyObject(pick)){
        if(confirm("下載確認?")){
            var pickdata = (JSON.stringify($('#PickDate').bootstrapTable('getAllSelections')));

            //console.log(json);
            $.ajax({
                url: "/Sell/S0001/pickList/",
                type: 'POST',
                data: {
                    en : $('#sel1').val(),
                    date : $('#date').val(),
                    pickdata : pickdata,
                },
                dataType: 'json',
                //async:false,
                success: function(data) {
                    var str = "";
                    //$('#PickDate').bootstrapTable('refresh')
                    data.forEach(function(item, index, array){
                        str += item.FUNC;
                        str += " " + item.SAOUT_NO;
                        str += " " + item.PR_NO;
                        str += " " + item.SAOUTTmany;
                        str += " " + item.HEIRSHIP;
                        str += " " + item.FORM_NO;
                        str += " " + item.LOTSHIP_LOCTION;
                        str += " " + item.LOTSHIP_DATE;
                        str += " "
                        str += "\r\n";
                    });
                    download(str, 'ITFILE.txt', 'text/plain');

                },
            });
        }
    }
    else
        alert('請選擇單號');
}

function download(content, fileName, contentType) {
    var a = document.createElement("a");
    var file = new Blob([content], {type: contentType});
    a.href = URL.createObjectURL(file);
    a.download = fileName;
    a.click();
}
function printPick(i){
    pick = $('#PickDate').bootstrapTable('getAllSelections');
    if(isEmptyObject(pick)){
        var str = "";
        pick.forEach(function(item, index, array){
            str += item.OGA01+",";
        });
        switch(i){
            case 1:
                window.open('http://DB.chiffon.local/ReportServer/Pages/ReportViewer.aspx?%2fKV%2f%E6%92%BF%E8%B2%A8%E5%96%AETT&rs:Command=Render'+'&fromCode='+str.substr(0,str.length-1));
                break;
            case 2:
                window.open('http://DB.chiffon.local/ReportServer/Pages/ReportViewer.aspx?%2fKV%2f%e6%92%bf%e8%b2%a8%e5%96%aeTT1&rs:Command=Render'+'&fromCode='+str.substr(0,str.length-1));
                break;
        }

        var pickdata = (JSON.stringify(pick));

            //console.log(json);
            $.ajax({
                url: "/Sell/S0001/pickPrint/",
                type: 'POST',
                data: {
                    pickdata : pickdata,
                },
                dataType: 'json',
                //async:false,
                success: function(data) {
                    $('#PickDate').bootstrapTable('refresh')
                },
            });
    }else
        alert('請選擇單號');
}

function CancelPrint(){
    pick = $('#PickDate').bootstrapTable('getAllSelections');
    if(isEmptyObject(pick)){
        var str = "";
        pick.forEach(function(item, index, array){
            str += item.OGA01+",";
        });


        var pickdata = (JSON.stringify(pick));

            //console.log(json);
            $.ajax({
                url: "/Sell/S0001/CancelPrint/",
                type: 'POST',
                data: {
                    pickdata : pickdata,
                },
                dataType: 'json',
                //async:false,
                success: function(data) {
                    $('#PickDate').bootstrapTable('refresh')
                },
            });
    }else
        alert('請選擇單號');
}

function printPickinfo(){
    var cc =document.getElementById('sel1')
	var dd =document.getElementById('date')
	//alert(dd.value +' ' + cc.value)
    window.open('http://192.168.66.172/result?type=pickup&sdate='+dd.value+'&place='+cc.value);
               
}

function printBoxinfo(){
    var cc =document.getElementById('sel1')
	var dd =document.getElementById('date')
	//alert(dd.value +' ' + cc.value)
	//shipmentReport?Report=box&Sdate=2021-12-03&beh_no=N
    //window.open('http://192.168.66.172/result?type=box&sdate='+dd.value+'&place='+cc.value);
    window.open('http://192.168.66.172/shipmentReport?Report=box&Sdate='+dd.value+'&beh_no='+cc.value);
}

function detailFormatter(index, row) {
    var html;
    $.ajax({
        url: "/Sell/S0001/ToDoList_s/",
        type: 'POST',
        data: {
            pickdata : row.OGA01,
        },
        dataType: 'html',
        async:false,
        success: function(data) {
            html = data;
        },
    });
    return html
}