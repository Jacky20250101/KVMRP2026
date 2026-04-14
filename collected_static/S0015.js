$(function(){
	
	$.ajax({
        url: "/Sell/S0015/shipline/",
        type: "POST",
        data: {"en" : ""},
        dataType: "json",
        success: function(data){
            var html = "";
            for(var i = 0;i < data.length;i++)
			{
                if(i==0)
					html += "<option selected value='" + data[i].OBZ01 + "'>" + data[i].OBZ02 + "</option>";
				else
					html += "<option value='" + data[i].OBZ01 + "'>" + data[i].OBZ02 + "</option>";
            }
            $("#sline").append(html)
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
        $('#tab1-tab').tab('show');
		$('#seltype').val('');
		$('#shippingData').bootstrapTable('load', []);
		$('#shippingData').bootstrapTable('refresh', {
        url: '/Sell/S0015/shippingData/'
		});
	});
	
	$('#btn2').click(function()
	{
        $('#tab2-tab').tab('show');
		$('#seltype').val('2');
		$('#CountData').bootstrapTable('load', []);
		$('#CountData').bootstrapTable('refresh')
	});

});

function setValue(input,index,field) 
{
	var value = $(input).val();
	$('#shippingData').bootstrapTable('updateCell', {
			index: index,       //行索引
			field: field,       //列名
			value: value 
	})
}
function genonchang(genval) {
    var gen02val = $('#gen02').val();  // 取得 #gen02 的新值
	// 刷新表格並傳遞過濾條件
	if($('#seltype').val()=="")
	{
		$('#shippingData').bootstrapTable('refresh', {
			queryParams: function(params) {
				var p = {
					date: $('#date').val(),
					en: "",
					sline: $('#sline').val(), // 获取sline的值
					gen02: genval, // 获取sline的值
				};
				return p;
			}
		});
	}else
	{
		$('#CountData').bootstrapTable('refresh', {
			queryParams: function(params) {
				var p = {
					date: $('#date').val(),
					en: "",
					sline: $('#sline').val(), // 获取sline的值
					gen02: genval,
				};
				return p;
			}
		});
		
	}
}

$('#gen02').on('keyup', function() {
    var gen02val = $('#gen02').val();  // 取得 #gen02 的新值
	//var currentval = event.target.value;
	//$('#gen02').val(gen02val)
    // 刷新表格並傳遞過濾條件
    genonchang(gen02val);
});


$('#sline').change(function() 
{
    if($('#seltype').val()=="")
	{
		$('#shippingData').bootstrapTable('refresh', {
			queryParams: function(params) {
				var p = {
					date: $('#date').val(),
					en: "",
					sline: $('#sline').val(), // 获取sline的值
					gen02: $('#gen02').val() // 获取sline的值
				};
				return p;
			}
		});
	}else
	{
		$('#CountData').bootstrapTable('refresh', {
			queryParams: function(params) {
				var p = {
					date: $('#date').val(),
					en: "",
					sline: $('#sline').val(), // 获取sline的值
					gen02: $('#gen02').val()
				};
				return p;
			}
		});
		
	}
});

function WriteTime(input,index,field) 
{
	var i1=0
	var val =$("#shiptime").val();
	if(val=="")
	{
		alert('請先輸入時間!!')
		$("#shiptime").focus();
		return false;
	}
	var rows = $('#shippingData').bootstrapTable('getData');
	$.each(rows, function (i, row)
	{
		//eval("var kk1 = row["+i1+"]."+colname);
		val =$("#shiptime").val();
		
		$('#shippingData').bootstrapTable('updateCell', {
		index: i1,       //行索引
		field: "TA_OGA021",       //列名
		value: val        //cell值
		})

		i1 += 1;
	});
}

function getOGBUD08(data) {
    var sum = 0;
    for (var i = 0; i < data.length; i++) {
        sum += parseFloat(data[i].OGBUD08) || 0; // 使用 || 0 处理可能的 NaN
    }
    return sum.toFixed(2);
}

function getOGB912(data) {
    var sum = 0;
    for (var i = 0; i < data.length; i++) {
        sum += parseFloat(data[i].OGB912) || 0; // 使用 || 0 处理可能的 NaN
    }
    return sum.toFixed(2);
}

$('#shippingData').bootstrapTable({
    columns:[ //欄位設定
        
        {field:'GEN02', title:'運送1', align:'left', width:8, widthUnit:'%', sortable:true},
		{field:'OGB01', title:'單號', align:'left', width:9, widthUnit:'%', visible:true, sortable:true},
		{field:'OGA032', title:'帳款客戶', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
        {field:'OGB06', title:'品項', align:'left', width:11, widthUnit:'%', visible:true, sortable:true},
        {field:'OGBUD08', title:'件數', align:'left', width:5, widthUnit:'%', visible:true, sortable:true
			,footerFormatter:getOGBUD08
		},
		{field:'OGB912', title:'重量', align:'left', width:5, widthUnit:'%', visible:true, sortable:true
			,footerFormatter:getOGB912
		},
        {field:'OGBUD02', title:'標籤', align:'left', width:4, widthUnit:'%', visible:true, sortable:true},
		{field:'TAOCC014', title:'區域', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
        {field:'TA_OGA021', title:'交貨時間', align:'left', width:9, widthUnit:'%', visible:true, sortable:true},
		{field:'OGA47', title:'車號', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
		{field:'TAOCC024', title:'送貨備註', align:'left', width:10, widthUnit:'%', sortable:true},
		{field:'OGA41', title:'起運地', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
		{field:'OGAUD04DESC', title:'運送2', align:'left', width:7, widthUnit:'%', sortable:true},
		{field:'OGB910', title:'單位', align:'left', width:4, widthUnit:'%', visible:true, sortable:true},
		
    ],
    classes:'table',
    url: "/Sell/S0015/shippingData/",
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
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            date: $('#date').val(),
            en: "",
			sline: $('#sline').val(),
			gen02: $('#gen02').val(),
        };
        return p;
    },
    onDblClickCell: function (field, value, row, $element) 
	{
        // 檢查雙擊的欄位名稱是否為 'OGAUD03_DESC'
		if (field === 'GEN02') 
		{
            if(value.length >0)
			{
				//let currentIndex = 0;
				$('#gen02').val(value)
				genonchang(value);

			}
        } 
    },

    /*onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },*/
    pageSize : 50, //一頁顯示幾筆
    pageList : [ 20, 30, 50, 100], //一頁顯示幾筆的選項
    rowStyle: function(row, index) {
	if (row.OGA41==="C10124") 
	{
		return {
		css: {
			classes: '',
			"background-color": "#FFA07A"
		}
		};
	}
	return {};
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

$('#CountData').bootstrapTable({
    columns:[ //欄位設定
        
        {field:'GEN02', title:'運送1', align:'left', width:10, widthUnit:'%', sortable:true},
		{field:'OGAUD04DESC', title:'運送2', align:'left', width:8, widthUnit:'%', sortable:true},
		{field:'OGB01', title:'單號', align:'left', width:4, visible:true, widthUnit:'%', sortable:true},
		{field:'OGA032', title:'帳款客戶', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'OGBUD08', title:'件數', align:'left', width:10, widthUnit:'%', visible:true, sortable:true
			,footerFormatter:getOGBUD08
		},
		{field:'OGB912', title:'重量', align:'left', width:10, widthUnit:'%', visible:true, sortable:true
			,footerFormatter:getOGB912
		},
		{field:'OGBUD02', title:'標籤單位', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
        {field:'OGB910', title:'單位', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
		{field:'TAOCC014', title:'區域', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'TA_OGA021', title:'交貨時間', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
		{field:'OGA47', title:'車號', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
		
    ],
    classes:'table',
    url: "/Sell/S0015/CountData/",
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
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            date: $('#date').val(),
            en: $('#sel1').val(),
			sline: $('#sline').val(),
			gen02: $('#gen02').val(),
        };
        return p;
    },
	onDblClickCell: function (field, value, row, $element) 
	{
        // 檢查雙擊的欄位名稱是否為 'OGAUD03_DESC'
		if (field === 'GEN02') 
		{
            if(value.length >0)
			{
				//let currentIndex = 0;
				$('#gen02').val(value)
				genonchang(value);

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

function ToExcel()
{
	var queryval = document.querySelector('.search-input').value;
    
	if(confirm("下載Excel?"))
	{
        $.ajax({
            url: "/Sell/S0015/download/",
            type: 'POST',
            data: {
                date: $('#date').val(),
				en: $('#sel1').val(),
				sline: $('#sline').val(),
				gen02: $('#gen02').val(),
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

function ToExcel1(){
    
	
	if(confirm("下載Excel?"))
	{
        $.ajax({
            url: "/Sell/S0015/download1/",
            type: 'POST',
            data: {
                date: $('#date').val(),
				en: $('#sel1').val(),
				sline: $('#sline').val(),
				gen02: $('#gen02').val(),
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
					en : "",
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
    var cc =""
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