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

    $('#btn1').click(function(){
        $('#shippingData').bootstrapTable('refresh', {
        url: '/Sell/S0014/shippingData/'
		});
	});
	
	$('#btn2').click(function(){
        $('#shippingData').bootstrapTable('refresh', {
        url: '/Sell/S0014/NoshipData/'
		});
	});

});

$('#shippingData').bootstrapTable({
    columns:[ //欄位設定
        {field:'checkbox', title:'選取', align:'center', width:10, visible:true, checkbox:true},
        {field:'OGA01', title:'出貨單號', align:'left', width:10, widthUnit:'%', sortable:true},
		{field:'OGB03', title:'項次', align:'left', width:4, visible:true, widthUnit:'%', sortable:true},
		{field:'SFB01', title:'工單', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'OGB04', title:'料號', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'OGB06', title:'品項', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'OCC02', title:'客戶', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'OGA69', title:'揀貨日期', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
		{field:'OGA02', title:'出貨日期', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'OGB092', title:'批號', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
		{field:'OGBUD02', title:'標籤單位', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'OGBUD08', title:'數量', align:'left', width:10, widthUnit:'%', visible:true, sortable:true,searchable:false},
		//{field:'FA_TEL1', title:'發料單號', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
		//{field:'SFEQTY', title:'發料數量', align:'left', width:10, widthUnit:'%', visible:true, sortable:true,searchable:false},
    ],
    classes:'table',
    url: "/Sell/S0014/shippingData/",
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
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
    toolbar : "#btnGroup",//加入按鈕群組
    queryParams: function(params){
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            date: $('#date').val(),
            en: $('#sel1').val(),
        };
        return p;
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
    rowAttributes: function (row, index) {
        // 根據條件判斷是否顯示 radio 按鈕
        if (row.OCC02=='' || !row.OCC02 || row.OGA01.length >14 || row.SFB01>'') {
            return {
                'data-checkbox-disabled': true // 加一個自定義屬性
            };
        }
        return {};
    },
    onPostBody: function () {
        // 根據自定義屬性，隱藏特定條件下的 radio
        $('tr[data-checkbox-disabled]').each(function () {
            $(this).find('input[type="checkbox"]').remove(); // 刪除 radio
        });
    }
});

$('#PickDate').bootstrapTable({
    columns:[ //欄位設定
        
        {field:'OGB04', title:'箱料號', align:'center', width:20, visible:true, sortable:true},
        {field:'SFE16', title:'數量', align:'center', width:20, visible:true, sortable:true,
            formatter: function (value) {
                // 格式化數字到小數點後兩位
                return value != null ? parseFloat(value).toFixed(2) : '0.00';
            }},

    ],
    classes:'table',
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
    singleSelect : true, //设置 true 將禁止多選。

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
    toolbar : "#btnGroup02",//加入按鈕群組
    queryParams: function(params){
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            en: $('#sel1').val(),
            qty : $('#qty').val(),
			pn: $('#pn').val(),
        };
        return p;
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
                url: "/Sell/S0014/pickAdd/",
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

function myFunction(){
    var cc =document.getElementById('sel1')
	var dd =document.getElementById('date')
	//alert(dd.value +' ' + cc.value)
	//shipmentReport?Report=box&Sdate=2021-12-03&beh_no=N
    //window.open('http://192.168.66.172/result?type=box&sdate='+dd.value+'&place='+cc.value);
    window.open('http://192.168.66.172/shipmentReport?Report=box&Sdate='+dd.value+'&beh_no='+cc.value);
}


function myFunction1() {
    ship = $('#shippingData').bootstrapTable('getAllSelections');
    if(isEmptyObject(ship)){
        var str = "";
        ship.forEach(function(item, index, array){
            str += item.SAGOOD_no+",";
        });
        window.open('http://DB.chiffon.local/ReportServer/Pages/ReportViewer.aspx?%2fKV%2f%e5%87%ba%e8%b2%a8%e5%96%ae5&rs:Command=Render'+'&Sm_no='+str.substr(0,str.length-1));
        $.ajax({
            url: "/Sell/S0014/shippingUp/",
            type: 'POST',
            data: {
                shipping : JSON.stringify(ship),
            },
            dataType: 'json',
            //async:false,
            success: function(data) {
                $('#shippingData').bootstrapTable('refresh')
            },
        });

    }else{alert('請選擇單號');}
}

function Wait() {
    $('#exampleModal').modal('hide');
	$('#shippingData').bootstrapTable('refresh');
}

function unWait() 
{
	var kk=0;
}