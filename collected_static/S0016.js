$(function(){
    $.ajax({
        url: "/main/",
        type: "POST",
        data: {"case" : "1"},
        dataType: "json",
        success: function(data){
            var html = "";
            for(var i = 0;i < data.length;i++)
			{
                if(i==0)
					html += "<option selected value='" + data[i].barcode_en + "'>" + data[i].FA_sname + "</option>";
				else
					html += "<option value='" + data[i].barcode_en + "'>" + data[i].FA_sname + "</option>";
            }
            $("#sel1").append(html)
        }
    });
	

    $('#datetimepicker').datetimepicker({
        defaultDate: new Date(),
        format: 'YYYY-MM-DD',
        locale: moment.locale('zh-tw')
    });
	$('#datetimepicker1').datetimepicker({
        defaultDate: new Date(),
        format: 'YYYY-MM-DD',
        locale: moment.locale('zh-tw')
    });

    $('#btn1').click(function()
	{
		$('#seltype').val('1');
		$('#tab1-tab').tab('show');

        $('#shippingData').bootstrapTable('refresh')
	});
	
	$('#btn2').click(function()
	{
		$('#seltype').val('2');
		$('#tab2-tab').tab('show');
		//$('#CountData').bootstrapTable('load', []);
		$('#PriceData').bootstrapTable('refresh')
        //OEBonchang();
	});

});

$('#oeb04').on('keyup', function() {
    var oeb04val = $('#oeb04').val();  // 取得 #gen02 的新值
	//var currentval = event.target.value;
	//$('#oeb04').val(oeb04val)
    // 刷新表格並傳遞過濾條件
    OEBonchang(oeb04val);
});

function OEBonchang(oebval) 
{
	if($('#seltype').val()=="2")
	{
		/*
		$('#PriceData').bootstrapTable('refresh', {
			queryParams: function(params) {
				var p = {
					date: $('#date').val(),
					en: "2",
					oeb04: oebval, // 获取sline的值
				};
				return p;
			}
		});*/
		$('#PriceData').bootstrapTable('refresh')
		
	}else
	{
		/*
		$('#shippingData').bootstrapTable('refresh', {
			queryParams: function(params) {
				var p = {
					date: $('#date').val(),
					en: "1",
					oeb04: oebval, // 获取sline的值
				};
				return p;
			}
		});*/
		$('#shippingData').bootstrapTable('refresh')
	}

}


$('#shippingData').bootstrapTable({
    columns:[ //欄位設定
        
        {field:'OEA01', title:'訂單', align:'left', width:10, widthUnit:'%', sortable:true},
		{field:'OEB03', title:'項次', align:'left', width:2, widthUnit:'%', sortable:true},
		{field:'OEA02', title:'出貨日', align:'left', width:5, visible:true, widthUnit:'%', sortable:true},
		{field:'OCC02', title:'送貨客戶', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
        {field:'TA_OCC017', title:'配貨順位', align:'left', width:4, widthUnit:'%', visible:true, sortable:true},
        {field:'OEB04', title:'料號', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
        {field:'IMA02', title:'品名', align:'left', width:12, widthUnit:'%', visible:true, sortable:true},
		{field:'OEB05', title:'單位', align:'left', width:4, widthUnit:'%', visible:true, sortable:true},
        {field:'OEBUD10', title:'訂單件數', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'OEB912', title:'訂單數量', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'OEB13', title:'單價', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'OEB24', title:'已出貨', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'OEB23', title:'未出貨', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'OEBUD13', title:'生產日', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'OEB16', title:'調撥日', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'OEB15', title:'出貨日', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'OAC02', title:'生產地', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'OEBUD04', title:'生產備註', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'CGEN02', title:'建立者', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'OEBUD01', title:'訂單備註', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
		{field:'TA_OEB12', title:'核準特賣日', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		
    ],
    classes:'table',
    url: "/Sell/S0016/QuoteData/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    //uniqueId:'id', //哪一個欄位是key
    //sortName:'id', //依照那個欄位排序
    //height : 450,
    pagination : true, //使否要分頁
    clickToSelect: true, //是否啟用點擊選中行
    striped: false, //是否顯示行間隔色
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
            date: $('#date').val(),
            en: "1",
			oeb04: $('#oeb04').val(),
        };
        return p;
    },
	onDblClickCell: function (field, value, row, $element) 
	{
        // 檢查雙擊的欄位名稱是否為 'OGAUD03_DESC'
		if (field === 'OEB04') 
		{
            if(value.length >0)
			{
				//let currentIndex = 0;
				$('#oeb04').val(value)
				OEBonchang(value)

			}
        } 
    },
    /*onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },*/
    pageSize : 50, //一頁顯示幾筆
    pageList : [ 20, 30, 50, 100], //一頁顯示幾筆的選項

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

$('#PriceData').bootstrapTable({
    columns:[ //欄位設定
        
        {field:'OEA01', title:'訂單', align:'left', width:10, widthUnit:'%', sortable:true},
		{field:'OEB03', title:'項次', align:'left', width:2, widthUnit:'%', sortable:true},
		{field:'OEA02', title:'訂單日', align:'left', width:5, visible:true, widthUnit:'%', sortable:true},
		{field:'OCC02', title:'送貨客戶', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
        {field:'TA_OCC017', title:'配貨順位', align:'left', width:4, widthUnit:'%', visible:true, sortable:true},
        {field:'OEB04', title:'料號', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
        {field:'IMA02', title:'品名', align:'left', width:12, widthUnit:'%', visible:true, sortable:true},
		{field:'OEB05', title:'單位', align:'left', width:4, widthUnit:'%', visible:true, sortable:true},
        {field:'OEBUD10', title:'訂單件數', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'OEB912', title:'訂單數量', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'OEB13', title:'單價', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'OEB24', title:'已出貨', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'OEB23', title:'未出貨', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'OEBUD13', title:'生產日', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'OEB16', title:'調撥日', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'OEB15', title:'出貨日', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'OAC02', title:'生產地', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'OEBUD04', title:'生產備註', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'CGEN02', title:'建立者', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'OEBUD01', title:'訂單備註', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
		{field:'TA_OEB12', title:'核準特賣日', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		
    ],
    classes:'table',
    url: "/Sell/S0016/QuoteData/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    //uniqueId:'id', //哪一個欄位是key
    //sortName:'id', //依照那個欄位排序
    //height : 450,
    pagination : true, //使否要分頁
    clickToSelect: true, //是否啟用點擊選中行
    striped: false, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : false, //设置 true 將禁止多選。

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
	showFooter:true,
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
    toolbar : "#btnGroup2",//加入按鈕群組
    queryParams: function(params){
        var p = {
            date: $('#date').val(),
            en: "2",
			oeb04: $('#oeb04').val(),
        };
        return p;
    },
	onDblClickCell: function (field, value, row, $element) 
	{
        // 檢查雙擊的欄位名稱是否為 'OGAUD03_DESC'
		if (field === 'OEB04') 
		{
            if(value.length >0)
			{
				//let currentIndex = 0;
				$('#oeb04').val(value)
				OEBonchang(value)

			}
        } 
    },
    /*onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },*/
    pageSize : 50, //一頁顯示幾筆
    pageList : [ 20, 30, 50, 100], //一頁顯示幾筆的選項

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

function SaveData(){

	if(confirm("交貨時間存檔確認?")){
        json = (JSON.stringify($('#shippingData').bootstrapTable('getData')));
		//alert(json)
        $.ajax({
            url: "/Sell/S0015/SaveData/",
            type: 'POST',
            data: {
                date: $('#date').val(),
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

function uonblur(){
    console.log($(this));
}

function QuoteExcel(stype){
    if(confirm("下載Excel?"))
	{
        $.ajax({
            url: "/Sell/S0016/download/",
            type: 'POST',
            data: {
                date: $('#date').val(),
				en: stype,
				oeb04: $('#oeb04').val(),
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

function PickShow()
{
    //pick = $('#shippingData').bootstrapTable('getSelections');
	//pick = $('#shippingData').bootstrapTable('getAllSelections');
	pick = $('#shippingData').bootstrapTable('getAllSelections');
	if( pick.length<=0)
	{
		alert('請選取資料!!');
		return false;
	}
	if( pick[0].OGA01.length>14)
	{
		alert('單號已轉過工單！');
		return false;
	}
	var newList = [];
	var pqty=0;
	var oitem="";
	
	$('#pn').val(pick[0].OGB04)
	$('#pname').val(pick[0].OGB06)
	$.each(pick, function(index, item) 
	{
		if(newList.length>0)
		{
			var existing = newList.find(function(e) {
			return e.OGB04 === item['OGB04'];
			});
			if (existing) {
				// 如果已經存在，累加 SFE16
				existing.SFE16 = Number(existing.SFE16) + Number(item['OGBUD08']) ;
			} 
			else 
			{
				alert(item['OGB04'] + '和前一筆料號不同,無法加入!!')
				// 如果不存在，新增一筆資料
				//newList.push({
				//	OGB04: item['OGB04'],
				//	SFE16: Number(item['OGBUD08'])
				//});
			}
		}else 
		{
			// 如果不存在，新增一筆資料
			newList.push({
				OGB04: item['OGB04'],
				SFE16: Number(item['OGBUD08']).toFixed(2)
			});
		}
	});
	//alert((JSON.stringify(newList)))
    if (newList.length > 0) 
	{
		$('#exampleModal').modal('show');
		$('#PickDate').bootstrapTable('load', newList); // 加載新資料
		$('#PickDate').bootstrapTable('refresh'); // 刷新表格
	} else {
		console.log('newList 是空的，沒有資料加載');
	}
}


function pickAdd(){
    //pick = $('#shippingData').bootstrapTable('getSelections');
	pick = $('#shippingData').bootstrapTable('getAllSelections');

    if( pick[0].OGA01.length>14)
	{
		alert('單號已轉過工單！');
		return false;
		
	}
	if($('#cerf').val()  =='')
	{
		alert('認證空白！');
		return false;
	}
	if($('#pn').val() =='')
	{
		alert('料號空白！');
		return false;
	}
	if(isEmptyObject(pick))
	{
		var pickform = (JSON.stringify($('#shippingData').bootstrapTable('getAllSelections')));
		
		var sval = "確認新增 "+ pick[0].OGB04 +" " + pick[0].OGB092 +" Qty:"+ pick[0].OGBUD08+"?"
        if(confirm(sval))
		{
           //console.log(json);
            $.ajax({
                url: "/Sell/S0015/pickAdd/",
                type: 'POST',
                data: {
                    WO : pick[0].IMN01,
                    PN : $('#pn').val(),
					en : $('#sel1').val(),
					date: $('#wodate').val(),
					cerf: $('#cerf').val(),
					pdata: pickform
                },
                dataType: 'json',
                //async:false,
                success: function(data) {
                    alert('處理成功');
                    unWait();
                    //$('#scan').bootstrapTable('refresh');
                    //alert('處理成功');
                    //console.log(data);
                },
                //beforeSend: $('#warehose_s').modal('hide'), //在完成請求前執行
                complete: Wait() // 完成送出請求後會執行
            });
        }
    }
    else
        alert('請選擇單號');
}


function Wait() {
    $('#exampleModal').modal('hide');
	$('#shippingData').bootstrapTable('refresh');
}

function unWait() 
{
	var kk=0;
}