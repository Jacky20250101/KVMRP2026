$(function(){
    //日期設定
    $('#datetimepicker').datetimepicker({
        format: 'YYYY-MM-DD',
        defaultDate: new Date(),
        locale: moment.locale('zh-tw')
    });

    $.ajax({
        url: "/main/getunit/",
        type: "POST",
        data: {"case" : "1"},
        dataType: "json",
        success: function(data){
            var html = "";
            for(var i = 0;i < data.length;i++){
                html += "<option value='" + data[i].unitno + "'>" + data[i].unitdesc + "</option>";
            }
            $("#unit").append(html)
        }
    });

    
});
let messageTimer = null;
const getStatusBox = () => $('#pdfStatusMessage');
const getStatusText = () => $('#statusText');
const getStatusIcon = () => $('#statusIcon');
// 封裝訊息控制中心
const MessageInfo = {
    // 顯示「進行中」
	show: function(msg) {
        
		if (messageTimer) {
            clearTimeout(messageTimer);
            messageTimer = null;
        }
        // 2. 顯示並設定為進行中狀態
        getStatusText().text(msg || '處理中...');
        getStatusIcon().show();
        getStatusBox()
            .removeClass('alert-success alert-danger')
            .addClass('alert-info')
            .stop(true, true)
            .fadeIn();

        // 3. 設定 10 秒（10000 毫秒）後自動關閉
        messageTimer = setTimeout(function() {
            getStatusBox().fadeOut(1000, function() {
                // 隱藏後的清理（可選）
                getStatusIcon().hide();
            });
            messageTimer = null; // 清除計時器變數
        }, 10000);
					  
    },

    // 顯示「成功」並在 5 秒後關閉
    success: function(msg) {
        
        if (messageTimer) clearTimeout(messageTimer);

        // 2. 更新樣式
        getStatusText().text(msg || '完成！');
        getStatusIcon().hide();
        getStatusBox().removeClass('alert-info alert-danger').addClass('alert-success')
                      .stop(true, true).show();

        // 3. 【核心修正】務必將計時器存入變數，並確保呼叫的是 getStatusBox()
        messageTimer = setTimeout(function() {
            console.log("計時器觸發：準備關閉訊息框");
            getStatusBox().fadeOut(function() {
                messageTimer = null; // 動畫結束後清空
            });
        }, 2000); // 6秒後關閉
    },

    // 顯示「失敗」並在 5 秒後關閉
    error: function(msg) {
        if (messageTimer) clearTimeout(messageTimer);

        getStatusText().text(msg || '發生錯誤');
        getStatusIcon().hide();
        getStatusBox().removeClass('alert-info alert-success').addClass('alert-danger')
                      .stop(true, true).show();

        messageTimer = setTimeout(function() {
            getStatusBox().fadeOut(function() {
                messageTimer = null;
            });
        }, 6000); // 錯誤訊息留久一點
    }
};

$('#btn1').click(function(){
    $('#tab1-tab').tab('show');
    $('#ProdData').bootstrapTable('refresh')
})
	


$('#tab1-tab').click(function()
{
	$('#tab1-tab').tab('show');
	$('#ProdData').bootstrapTable('refresh')
})


function cellStyle(value, row, index) {
    if (value == "Y"){
        return {classes:"text-danger"}
    }
    return{classes:""}
}


$('#ProdData').bootstrapTable({
    columns:[ //欄位設定
        {field:'partno', title:'專案代碼', align:'left', width:14, widthUnit:'%', visible:true, sortable:true},
        {field:'partdesc', title:'名稱', align:'left', width:25, widthUnit:'%', visible:true, sortable:true},
		{field:'remark', title:'說明', align:'left', width:25, widthUnit:'%', visible:true, sortable:true},
    ],
    classes:'table',
    url: "/AC/A0005/PROD/",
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
            PickMin(row.partno,row.partdesc,row.remark);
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

function PickMin(partno,partdesc,remark)
{
	$('#tab2-tab').tab('show');
	$('#mode').val('1');
	$('#projectno').val(partno);
    // 設定 select 的值
    $("#projectname").val(partdesc)
	$("#remark").val(remark)
       
}

function Additem()
{
	$('#tab2-tab').tab('show');
	var colinfo = ["mode","compid"];
	$('#mode').val('0');
	$("input[name='w']").each(function () {
    let id = $(this).attr("id");

		if (colinfo.includes(id)) {
			return; // 跳過在 colinfo 裡的 input
    }
    $(this).val(''); // 清空 input 值
	});
	
}



function setValue(input,index,field,TName) 
{
	var value = $(input).val();
	var val2=""
	if (TName =="PickMin")
	{
		var rows = $('#PickMin').bootstrapTable('getData')
		val2 = rows[index].MSTATUS;
		if(val2 !="N")
		{
			$('#'+TName).bootstrapTable('updateCell', {
				index: index,       //行索引
				field: "MSTATUS",       //列名
				value: "U" 
			})
		}
	}
	else if(TName =="PickDetail")
	{
		//val2 = $('#'+index+'STATUS').val();
		var rows = $('#PickDetail').bootstrapTable('getData')
		val2 = rows[index].STATUS ;
		if(val2 !="N")
		{
			$('#'+TName).bootstrapTable('updateCell', {
				index: index,       //行索引
				field: "STATUS",       //列名
				value: "U" 
			})
		}
	}
	
	$('#'+TName).bootstrapTable('updateCell', {
			index: index,       //行索引
			field: field,       //列名
			value: value 
	})
	
    //console.log('rows1', rows);
}

function Saveit() 
{
	
	var intcol = [""];
	if(confirm( " 確認存檔?"))
	{
		let data = {};
		$("input[name='w']").each(function () 
		{
			let id = $(this).attr("id");   // 用 id 當 key
			let val = $(this).val();       // 取值
			if (intcol.includes(id)) {
				data[id] = val ? parseFloat(val) : 0;
			} else {
				data[id] = val;  // 保持字串
			}
		});
		//alert(json)
        $.ajax({
            url: "/API/Savecommon/",
            type: 'POST',
            data: JSON.stringify({
                datas : data,
				//unitdesc : $('#unitdesc').val(),
				pkkey : "compid,projectno",
				columns : "compid,projectno,projectname,remark",
				tablename : "aacProject",
				mode : $('#mode').val(),
            }),
			contentType: "application/json; charset=utf-8",
            dataType: 'json',
            //async:false,
            success: function(data) {

                 MessageInfo.show(data.resp);
            },
			complete : uonblur()
        });
    }
}

function Save3() 
{
	if(confirm( " 確認存檔?")){
        json = (JSON.stringify($('#PickDetail').bootstrapTable('getData')));
		//alert(json)
        $.ajax({
            url: "/AC/A0003/aacrptzci/",
            type: 'POST',
            data: {
                tbid: $('#TBID').val(),
				seqno: $('#seqno').val(),
                data : json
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
parts=[ 
        {field:'parttype', title:'類別代碼', align:'center', width:25, visible:true, sortable:true},
        {field:'typedesc', title:'名稱', align:'center', width:80, visible:true, sortable:true},        
    ]

unit=[ 
        {field:'parttype', title:'單位代碼', align:'center', width:25, visible:true, sortable:true},
        {field:'typedesc', title:'名稱', align:'center', width:80, visible:true, sortable:true},        
    ]

function selparttype(stype) 
{
    var defaultCol=parts
	if (stype==='unit')
		defaultCol=unit
	$('#exampleModal').modal('show');
	$('#seltype').val(stype)
	$('#part_data').bootstrapTable('refreshOptions', {
			columns: defaultCol, // 使用 btn1 的列配置
        });
		
}


	
$('#part_data').bootstrapTable({
    columns:[],
    classes:'table',
    url: "/BA/BA001/parttype/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    uniqueId:'parttype', //哪一個欄位是key
    sortName:'parttype', //依照那個欄位排序
    height : 450,
    pagination : true, //使否要分頁
    clickToSelect: true, //是否啟用點擊選中行
    striped: true, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : true, //设置 true 將禁止多選。
    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
    toolbar : "#toolbar",//加入按鈕群組
    queryParams: function(params){
        var p = {

            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            seltype: $('#seltype').val(),
        };
        return p;
    },
    onDblClickRow: function (row) {
		if(row)
		{
			
			if ($('#seltype').val()==="unit")
			{
				$("#unit").val(row.parttype);
				$("#unitdesc").val(row.typedesc);
			}
			else
			{
				$("#parttype").val(row.parttype);
				$("#typedesc").val(row.typedesc);
			}
			$('#exampleModal').modal('hide');
		}
    },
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







function uonblur(){
    console.log($(this));
}



