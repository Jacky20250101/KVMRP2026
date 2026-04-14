$(function(){
    //日期設定
    $('#datetimepicker').datetimepicker({
        format: 'YYYY-MM-DD',
        defaultDate: new Date(),
        locale: moment.locale('zh-tw')
    });


    $('#btn1').click(function()
	{
        $('#tab1-tab').tab('show');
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

$('#PickDate').bootstrapTable({
    columns:[ //欄位設定
        {field:'userno', title:'帳號', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
        {field:'username', title:'名稱', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'deptno', title:'部門', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'employeeno', title:'工號', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'disabled', title:'停用狀態', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'susedate', title:'開始日', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'eusedate', title:'結束日', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
    ],
    classes:'table',
    url: "/SYS/SY001/UserList/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    //uniqueId:'id', //哪一個欄位是key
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
    toolbar : "#warehoseBtn",//加入按鈕群組
    queryParams: function(params){
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
        };
        return p;
    },
    onDblClickRow: function (row) {
            // 當點擊大類表格某行時，調用載入中類的方法
            PickMin(row.userno,row.username);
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

$('#Pickuser').bootstrapTable({
    columns:[ //欄位設定
        {field:'moduno', title:'代號', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
        {field:'modudesc', title:'名稱', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
		{field:'funcno', title:'程式代碼', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'funcdesc', title:'程式名稱', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
		{field:'addrgt', title:'制單', align:'center', width:5, widthUnit:'%', visible:true, sortable:true,
        formatter: checkboxFormatter
        },
		{field:'viewrgt', title:'瀏覽', align:'center', width:5, widthUnit:'%', visible:true, sortable:true,
        formatter: checkboxFormatter
        },
		{field:'modrgt', title:'修改', align:'center', width:5, widthUnit:'%', visible:true, sortable:true,
            formatter: checkboxFormatter
        },
        {field:'delrgt', title:'刪除', align:'center', width:5, widthUnit:'%', visible:true, sortable:true,
        formatter: checkboxFormatter
        },
    ],
    classes:'table',
    url: "/SYS/SY002/asyuserrgt/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    //uniqueId:'id', //哪一個欄位是key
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
    toolbar : "#warehoseBtn",//加入按鈕群組
    queryParams: function(params){
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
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
$('#tab1-tab').click(function()
{
	$('#tab1-tab').tab('show');
	
})
$('#tab2-tab').click(function()
{
	$('#tab2-tab').tab('show');
	
})


function checkboxFormatter(value, row, index, field) {
    return `<input type="checkbox" ${value ? 'checked' : ''} data-index="${index}" data-field="${field}" class="rgt-checkbox">`;
}

// 監聽 checkbox 變化並更新資料
$(document).on('change', '.rgt-checkbox', function() {
    let index = $(this).data('index'); // 取得 row 索引
    let field = $(this).data('field'); // 取得欄位名稱 (addrgt, viewrgt, modrgt, delrgt)
    let checked = $(this).is(':checked'); // 取得是否勾選

    // 更新 Bootstrap Table 的資料
    let tableData = $('#Pickuser').bootstrapTable('getData');
    tableData[index][field] = checked ? 1 : 0;

    console.log(`更新 ${field} 資料:`, tableData[index]); // 可檢查更新後的資料
});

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

function Additem(userno)
{
	$('#tab2-tab').tab('show');
	$('#mode').val('1');
	$('#userno').val('') // 將數據加載到中類表格
	$('#lname').val('') // 將數據加載到中類表格
	$('#employeeno').val('') // 將數據加載到中類表格
	$('#susedate').val('') // 將數據加載到中類表格
	$('#eusedate').val('') // 將數據加載到中類表格
	 $("#disabled").val('')
	$('#offtel').val('')
	$('#movetel').val('')
	$('#password').val('')
	$('#deptno').val('');

}

function PickMin(userno,username)
{
	$('#tab2-tab').tab('show');
	//$('#actpdesc').val(actpdesc);
	//$('#dctype').val(dctype);

    // 設定 select 的值
    // 設定 select 的值
	$('#mode').val('1');
    $('#userid').val(userno);
    $('#username').val(username);
	$.ajax({
		url: '/SYS/SY002/asyuserrgt/', // 替換為實際 API 路徑
		type: 'POST',
		data: { userno:userno },
		success: function (data) {
			$('#Pickuser').bootstrapTable('load', data); // 將數據加載到中類表格
		}
	});

}
function Saveit()
{
	if( $('#userid').val() !="" && confirm( " 確認存檔?")){
        var json = JSON.stringify($('#Pickuser').bootstrapTable('getData'));
		var reqData = encodeURIComponent(json);
        $.ajax({
            url: "/SYS/SY002/Saveit/",
            type: 'POST',
            data: {
                userid: $('#userid').val(),
                data : reqData
            },
            dataType: 'json',
            //async:false,
            success: function(data) {
                //unWait()
                //$('#scan').bootstrapTable('refresh');
            },
        });
    }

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