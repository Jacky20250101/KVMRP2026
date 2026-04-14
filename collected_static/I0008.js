
window.operateEvents = {
        'click .addToMyCourse' : function(e, value, row, index) {
            alert(row.ISEQ);
            alert(e);
            alert(value);
            alert(index);
        },
        'click .myCourse' : function(e, value, row, index) {
            $('#warehose_s').bootstrapTable('refresh',{
                query:{
                    en: $('#sel1').val(),
                    PN: row.PN,
                    LOTNO: row.LOTNO
                }});
        }
}


$(function(){
	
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


    $('#datetimepicker').datetimepicker({
        defaultDate: moment().subtract(365, 'days'),
        format: 'YYYY-MM-DD',
        locale: moment.locale('zh-tw')
    });
	
	$('#datetimepicker1').datetimepicker({
        defaultDate: new Date(),
        format: 'YYYY-MM-DD',
        locale: moment.locale('zh-tw')
    });

    
});
function getRecentDates() {
    var today = new Date();
    var yesterday = new Date();
    yesterday.setDate(today.getDate() - 1);

    var formatDate = (date) => date.toISOString().split('T')[0]; // 轉換為 YYYY-MM-DD 格式
    return [formatDate(today), formatDate(yesterday)];
}

var pnColorMap = {}; // 用來記錄每個 PN 對應的顏色
var colorList = [
    "#fffae2", // 0 - 金色
    "#ebf6fc", // 2 - 淺藍色
	"#f7ffeb", // 1 - 黃綠色
    "#FAF8F9", // 3 - 
    "#f4f4f0", // 4 - 淡紫色
    "#e4fee4", // 5 - 淺綠色
    "#f4f3ee", // 6 - 淺鮭魚色
    "#f0f7ff", // 7 - 暗青色
    "#f7e6c4", // 8 - 小麥色
    "#b9d4d6"  // 9 - 猩紅色
];
var redcolor = "#b9d4d6"
    

var defaultColumns = [
    {field:'PN', title:'料號', align:'left', width:9, visible:true, widthUnit:'%', sortable:true},
	{field:'PR_NAME', title:'品名', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
	{field:'FS', title:'氣水冷', align:'center', width:5, widthUnit:'%', visible:true, sortable:true},
	{field:'SM_DATE', title:'生產日', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
	{field:'LOTNO', title:'批號', align:'left', width:9, widthUnit:'%', visible:true, sortable:true},
	{field:'PICS', title:'件數', align:'left', width:7, widthUnit:'%', visible:true, sortable:true},
	{field:'PWET', title:'定重', align:'right', width:7, widthUnit:'%', visible:true, sortable:true},
	{field:'NWET', title:'實重', align:'right', width:7, widthUnit:'%', visible:true, sortable:true},
	{field:'IMG10', title:'TT庫存', align:'right', width:7, widthUnit:'%', visible:true, sortable:true},
	{field:'PR_SIZE', title:'單位', align:'center', width:7, widthUnit:'%', visible:true, sortable:true},
	{field:'operate', title:'操作',align:'center',width:7,widthUnit:'%',searchable:false,events : operateEvents,formatter: operateFormatter}
];

var FrozenColumns = [
    {field:'PN', title:'料號', align:'left', width:10, visible:true, widthUnit:'%', sortable:true},
	{field:'PR_NAME', title:'品名', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
	{field:'SM_DATE', title:'生產日', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
	{field:'PR_SIZE', title:'單位', align:'center', width:7, widthUnit:'%', visible:true, sortable:true},
	{field:'LOTNO', title:'批號', align:'left', width:9, widthUnit:'%', visible:true, sortable:true},
	{field:'PICS', title:'件數', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
	{field:'PWET', title:'重量', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
	{field:'operate', title:'操作',align:'center',width:7,widthUnit:'%',searchable:false,events : operateEvents,formatter: operateFormatter}
];

var columnsWithWKNO = [
    {field:'WKNO', title:'工單', align:'left', width:11, visible:true, widthUnit:'%', sortable:true},
	{field:'PN', title:'料號', align:'left', width:9, visible:true, widthUnit:'%', sortable:true},
	{field:'PR_NAME', title:'品名', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
	{field:'SM_DATE', title:'生產日', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
	{field:'PR_SIZE', title:'單位', align:'center', width:7, widthUnit:'%', visible:true, sortable:true},
	{field:'LOTNO', title:'批號', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
	{field:'PICS', title:'件數', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
	{field:'PWET', title:'重量', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
];

$('#btn1').click(function()
{
	
	$('#seltype').val('1');
	//$('#shippingData').bootstrapTable('load', []);
	$('#shippingData').bootstrapTable('refreshOptions', {
        url: "/Inventory/I0008/StockQuery/", // btn1 对应的 URL
        columns: defaultColumns // 使用 btn1 的列配置
    });
});
	
$('#btn2').click(function()
{
	$('#seltype').val('2');
	$('#shippingData').bootstrapTable('refreshOptions', {
        url: "/Inventory/I0008/SixQuery/", // btn1 对应的 URL
        columns: columnsWithWKNO // 使用 btn1 的列配置
    });
	//$('#shippingData').bootstrapTable('refresh');
});

$('#btn3').click(function()
{
	$('#seltype').val('3');
	$('#shippingData').bootstrapTable('refreshOptions', {
        url: "/Inventory/I0008/FrozenQuery/", // btn1 对应的 URL
        columns: defaultColumns // 使用 btn1 的列配置
    });
	//$('#shippingData').bootstrapTable('refresh');
});

$('#btn4').click(function()
{
	$('#seltype').val('4');
	$('#shippingData').bootstrapTable('refreshOptions', {
        url: "/Inventory/I0008/NoneFrozenQuery/", // btn1 对应的 URL
        columns: defaultColumns // 使用 btn1 的列配置
    });
	//$('#shippingData').bootstrapTable('refresh');
});

	
function operateFormatter(value, row, index) {
        return [
            '<button type="button" class="myCourse btn btn-primary" data-toggle="modal" data-target="#exampleModal">明細</button>'
            ].join('');
}

$('#shippingData').bootstrapTable({
    columns:defaultColumns,
    classes:'table',
    url: "/Inventory/I0008/StockQuery/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    //uniqueId:'id', //哪一個欄位是key
    //sortName:'id', //依照那個欄位排序
    //height : 450,
    pagination : true, //使否要分頁
    clickToSelect: true, //是否啟用點擊選中行
    striped: true, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : false, //设置 true 將禁止多選。

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
	showFooter:true,
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
    toolbar : "#btnGroup1",//加入按鈕群組
    queryParams: function(params){
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            sdate: $('#sdate').val(),
			edate: $('#edate').val(),
			en: $('#sel1').val(),
			pn:$('#pn').val()
        };
        return p;
    },
    

    /*onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },*/
    pageSize : 100, //一頁顯示幾筆
    pageList : [ 20, 30, 50, 100],

    // 設定每一列的樣式
     rowStyle: function(row, index) {
        var pn = row.PN;
        var color;
		if (pnColorMap[pn]) 
		{
            color = pnColorMap[pn];
        } else 
		{
            // 否則根據 row index 的個位數來選擇顏色
            color = colorList[index % 10];
            pnColorMap[pn] = color; // 記錄該 PN 所對應的顏色
        }

        return {
            css: {
                "background-color": color
            }
        };
    }, //一頁顯示幾筆的選項
	onDblClickCell: function (field, value, row, $element) 
	{
        // 檢查雙擊的欄位名稱是否為 'OGAUD03_DESC'
		if (field === 'PN' ) 
		{
            if(value.length >0)
			{
				//let currentIndex = 0;
				$('#pn').val(value)
				genonchang();

			}
        } 
    },
    formatRecordsPerPage:function(pageSize) {
        return '&nbsp;&nbsp;每頁顯示' + pageSize + '筆';
    },
    formatShowingRows:function(fromIndex, toIndex, totalSize) {
        //目前第幾頁
        var currentPage = Math.ceil(fromIndex / this.pageSize);
        //總共幾頁
        var totalPageCount = Math.ceil(totalSize / this.pageSize);
        return '第'+currentPage+'頁&nbsp;&nbsp;共'+totalPageCount+'頁';
    },

    
});
//IMG01,IMG02,IMD02,IMG03,IMG04,IMG10

$('#warehose_s').bootstrapTable({
    columns:[ //欄位設定
        
        {field:'IMG02', title:'倉庫NO', align:'center', width:8, widthUnit:'%', visible:true, sortable:true},
		{field:'IMD02', title:'倉庫', align:'center', width:15, widthUnit:'%', visible:true, sortable:true},
        {field:'IMG01', title:'料號', align:'center', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'IMA02', title:'名稱', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
		{field:'IMG03', title:'儲位', align:'left', width:15, widthUnit:'%', visible:true, sortable:true},
        {field:'IMG04', title:'批號', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
		{field:'IMG10', title:'重量', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
    ],
    classes:'table',
    url: "/Inventory/I0008/TTStock/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    uniqueId:'id', //哪一個欄位是key
    sortName:'id', //依照那個欄位排序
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
    toolbar : "#warehos_seBtn",//加入按鈕群組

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

function uonblur(){
    console.log($(this));
}


function genonchang() {
    var pnval = $('#pn').val();  // 取得 #gen02 的新值
	//alert($('#seltype').val())
	//alert(pnval)
	// 刷新表格並傳遞過濾條件
	if($('#seltype').val()=="" || $('#seltype').val()=="1")
	{
		$('#shippingData').bootstrapTable('refreshOptions', {
        url: "/Inventory/I0008/StockQuery/", // btn1 对应的 URL
        columns: defaultColumns // 使用 btn1 的列配置
		});
	
	}
	else if($('#seltype').val()=="3")
	{
		$('#shippingData').bootstrapTable('refreshOptions', {
        url: "/Inventory/I0008/FrozenQuery/", // btn1 对应的 URL
        columns: defaultColumns // 使用 btn1 的列配置
		});
	}
	else if($('#seltype').val()=="4")
	{
		$('#shippingData').bootstrapTable('refreshOptions', {
        url: "/Inventory/I0008/NoneFrozenQuery/", // btn1 对应的 URL
        columns: defaultColumns // 使用 btn1 的列配置
		});
	}
	else
	{
		
		$('#shippingData').bootstrapTable('refreshOptions', {
			url: "/Inventory/I0008/FrozenQuery/", // btn1 对应的 URL
			columns: columnsWithWKNO // 使用 btn1 的列配置
		});
			
	}
}


function ToExcel()
{
	if($('#seltype').val()=="")
	{
		alert("請先按查詢後再下載!!")
		return false;
	}
	var tname="產品庫存"
	switch ($('#seltype').val()) {
	  case "2":
			tname="工單生產庫存"
		break;
	  case "3":
			tname="凍品庫存"
		break;
	  case "4":
			tname="凍品庫存(凍硬)"
		break;	
	  default:
		
		// 當 expression 不符合任何 case 時執行的程式碼
	}
	
	if(confirm("下載" + tname +"Excel?"))
	{
        $.ajax({
            url: "/Inventory/I0008/download/",
            type: 'POST',
            data: {
                sdate: $('#sdate').val(),
				en: $('#sel1').val(),
				edate: $('#edate').val(),
				pn: $('#pn').val(),
				stype: $('#seltype').val(),
            },
            dataType: 'json',
            //async:false,
            success: function(data) 
			{
				if (data.url && data.url.trim() !== "") { 
				
				var furl = "http://192.168.66.172/UploadFile/" + data.url;
				window.location.href = furl; 
				}else
				{
						alert("無資料!");
				}
	
				
			},
			error: function(error) {
				console.error('API call failed:', error);
			},
            //beforeSend: unWait(), //在完成請求前執行
            //complete: Wait() // 完成送出請求後會執行
			
        });
    }
}

function Wait() {
    $('#exampleModal').modal('hide');
}



function unWait() 
{
	var kk=0;
}