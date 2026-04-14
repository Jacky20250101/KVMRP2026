$(function(){
    //日期設定
    $('#datetimepicker').datetimepicker({
        format: 'YYYY-MM-DD',
        defaultDate: new Date(),
        locale: moment.locale('zh-tw')
    });



    
});

$('#btn1').click(function(){
    $('#tab1-tab').tab('show');
    $('#ProdData').bootstrapTable('refresh')
})
	


$('#tab1-tab').click(function()
{
	$('#tab1-tab').tab('show');
	$('#PickDate').bootstrapTable('refresh')
})


function cellStyle(value, row, index) {
    if (value == "Y"){
        return {classes:"text-danger"}
    }
    return{classes:""}
}

function Saveit()
{
	if(confirm( " 確認存檔?")){
        json = (JSON.stringify($('#PickDetail').bootstrapTable('getData')));
		//alert(json)
        $.ajax({
            url: "/BA/BA002/Saveit/",
            type: 'POST',
            data: {
                unitno: $('#unitno').val(),
				unitdesc: $('#unitdesc').val(),
                mode: $('#mode').val(),
            },
            dataType: 'json',
            //async:false,
            success: function(data) {
                //unWait()
                //$('#scan').bootstrapTable('refresh');
                alert('處理成功');
            },
            //beforeSend: unWait(), //在完成請求前執行
            //complete: Wait() // 完成送出請求後會執行
			complete : uonblur()
        });
    }



}

$('#ProdData').bootstrapTable({
    columns:[ //欄位設定
        {field:'unitno', title:'代號', align:'left', width:14, widthUnit:'%', visible:true, sortable:true},
        {field:'unitdesc', title:'名稱', align:'left', width:25, widthUnit:'%', visible:true, sortable:true},
    ],
    classes:'table',
    url: "/BA/BA002/unitList/",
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
    toolbar : "#btnGroup",//加入按鈕群組
    queryParams: function(params){
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
        };
        return p;
    },
    onDblClickRow: function (row) {
            // 當點擊大類表格某行時，調用載入中類的方法
            PickMin(row.unitno,row.unitdesc);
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

function PickMin(partno,partdesc)
{
	alert(partno)
    alert(partdesc)
    $('#tab2-tab').tab('show');
	$('#unitno').val(partno);
    // 設定 select 的值
    $("#unitdesc").val(partdesc)
	//$('#MinData').modal('show');
    $("#mode").val('1')
}



function uonblur(){
    console.log($(this));
}


