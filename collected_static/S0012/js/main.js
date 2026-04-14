$(function(){
    $.ajax({
        url: "/main/",
        type: "POST",
        data: {"case" : "1"},
        dataType: "json",
        success: function(data){
            var html = "";
            for(var i = 0;i < data.length;i++){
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

    $('#btn1').click(function(){
        $('#produceData').bootstrapTable('refresh')
    })
	
	

});
/*
	$('#produceData').on('blur', '.lotno-input', function () {
    var index = $(this).data('index');
    // 在這裡保存值，例如使用 setValue 函數
    setValue(index);
	});

	$('#produceData').on('click', '.lotno-input', function () {
		var index = $(this).data('index');
		
		// 在這裡處理點擊事件，例如使用 handleLotNoClick 函數
		handleLotNoClick(this, index);
		this.focus()
	});
*/
function setValue(index) {
    var rows = $('#produceData').bootstrapTable('getData');
    $.each(rows, function (i, row)
    {
        if (row.index == (index + 1))
        {
            var lot1 = $("#" + index + "LOTNO").val()
			row.LOTNO = lot1;
            
            $('#produceData').bootstrapTable('updateCell', {
			index: index,       //行索引
			field: "LOTNO",       //列名
			value: lot1        //cell值
		})
            return false;
        }
    });
    //console.log('rows1', rows);
}

function handleLotNoClick(input, index) 
{
    
	var lotNoValue = input.value.trim();
    if (lotNoValue == '') 
	{
        var rows = $('#produceData').bootstrapTable('getData')
		var imn06Value = rows[index].IMN06;
        input.value = imn06Value.substring(0, 6);
		rows[index].LOTNO = imn06Value.substring(0, 6);
		$('#produceData').bootstrapTable('updateCell', {
			index: index,       //行索引
			field: "LOTNO",       //列名
			value: imn06Value.substring(0, 6)
		})
		
    }
}


function enterTT(){
    if(confirm("批號修改確認?")){
        json = (JSON.stringify($('#produceData').bootstrapTable('getData')));
		//alert(json)
        $.ajax({
            url: "/Sell/S0010/enterTT/",
            type: 'POST',
            data: {
                date: $('#date').val(),
				en : $('#sel1').val(),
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
function download(){
    if(confirm("下載Excel?")){
        //json = (JSON.stringify($('#produceData').bootstrapTable('getData')));
		//alert(json)
        $.ajax({
            url: "/Sell/S0010/download/",
            type: 'POST',
            data: {
                date: $('#date').val(),
				en : $('#sel1').val(),
            },
            dataType: 'json',
            //async:false,
            success: function(data) 
			{
				alert(data.url)
				var furl = "http://192.168.66.172/UploadFile/" + data.url
				window.location.href = furl; 
			},
			error: function(error) {
				console.error('API call failed:', error);
			},
            //beforeSend: unWait(), //在完成請求前執行
            //complete: Wait() // 完成送出請求後會執行
			
        });
    }
}
function uonblur(){
    console.log($(this));
}



//WorkOrder,Cerf,PN,PName,sum(qty) as qty ,sum(PrintWeight) as weight,sum(stockqty) stockqty,sum(stockweight) as stockweight" +
                        //",PackageCode,sum(Pickpics) as Pickpics,sum(Pickback) as Pickback,sum(DeleteWeight) as DeleteWeight//
$('#produceData').bootstrapTable({
    columns:[ //欄位設定
        //{field:'checkbox', title:'選取', align:'center', width:20, visible:true, checkbox:true},
		{ field: 'index', title: 'SN', align: 'center', width: 1, visible: true, sortable: false,
                formatter: function (value, row, index) {
                    return row.index = index + 1;
                } },
        {field:'OGB31', title:'訂單', align:'center', width:'10%', visible:true, sortable:true},
		{field:'OGB32', title:'NO', align:'center', width: 1, visible:true, sortable:false},
		{field:'IMMUD13', title:'揀貨日', align:'left', width:'8%', visible:true, sortable:true},
        {field:'OGA032', title:'客戶', align:'left', width:'5%', visible:true, sortable:true},
        {field:'IMNUD06', title:'出貨單', align:'left', width:'8%', visible:true, sortable:true},
		{field:'IMN03', title:'料號', align:'left', width:'8%', visible:true, sortable:true},
		{field:'IMA02', title:'品名', align:'left', width:'8%', visible:true, sortable:true},
		{field:'IMNUD10', title:'件數', align:'center', width:'5%', visible:true, sortable:true},
		{field:'IMN32', title:'重量Kg', align:'center', width:'5%', visible:true, sortable:true},
		{field:'IMN06', title:'批號', align:'center', width:'5%', visible:true, sortable:true
		,formatter: function (value, row, index) {
			return "<input style='width: 80px;' class='IMN06-input' id='" + index + "IMN06' data-index='" + index + "'  type='text' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{
                field: 'LOTNO', title: '新批號', align: 'left', width: 5, visible: true, sortable: true,
                formatter: function (value, row, index) {
                    return "<input style='width: 80px;' class='lotno-input' id='" + index + "LOTNO' data-index='" + index + "' onclick='handleLotNoClick(this, " + index + ")' onblur='setValue(" + index + ")' type='text' value='" + (value === undefined ? '' : value) + "'></input>"
                } },
        {field:'IMNUD05', title:'單位', align:'center', width:'5%', visible:true, sortable:true},		
		{field:'IMN01', title:'調撥單', align:'left', width:'5%', visible:true, sortable:true},
		{field:'IMN02', title:'NO', align:'left', width: 1, visible:true, sortable:true},
		{field:'IMN04', title:'倉庫', align:'left', width:'5%', visible:true, sortable:true},
		{field:'IMM04', title:'不能改', align:'left', width: '6%', visible:true, sortable:true},

    ],
    classes:'table',
    
	url: "/Sell/S0010/produceQuery/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    //uniqueId:'id', //哪一個欄位是key
    //sortName:'id', //依照那個欄位排序
    //height : 450,
    pagination : true, //使否要分頁
    //clickToSelect: false, //是否啟用點擊選中行
    sortable: true, //是否啟用排序
    //singleSelect : false, //设置 true 將禁止多選。
    //exportDataType: 'all',//資料匯出'','all','selected'
    //exportTypes: ['json', 'xml', 'csv', 'txt', 'sql', 'excel'],//輸出格式

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
    //toolbar : "#warehoseBtn",//加入按鈕群組
    queryParams: function(params){
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            date: $('#date').val(),
            en: $('#sel1').val(),

        };
        return p;
    },
	rowStyle: function (row, index) {
        // Check the value of IMM04 for each row
        if (row.IMM04 == 'Y') {
            // If IMM04 is 'Y', return a style to make the row red
            return { classes: 'bg-info' }; // You can use other classes like 'bg-danger'  'bg-warning' depending on your styling
        }
        // Default styling for other rows
        return {};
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