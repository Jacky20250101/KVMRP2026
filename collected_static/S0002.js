$(function(){

    $('#datetimepicker').datetimepicker({
        format: 'YYYY-MM-DD',
        defaultDate: moment().subtract(180, 'days'),
        locale: moment.locale('zh-tw')
    });
    
	$('#datetimepicker_end').datetimepicker({
        format: 'YYYY-MM-DD',
        defaultDate: new Date(),
        locale: moment.locale('zh-tw')
    });
	
    $('#btn1').click(function()
	{
        $('#tab1-tab').tab('show');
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
function setValue(input,index,field) 
{


	var value = $(input).val();
	$('#produceData').bootstrapTable('updateCell', {
			index: index,       //行索引
			field: field,       //列名
			value: value 
	})
    //console.log('rows1', rows);
}

function addRow(input, index) 
{
	
	if ($('#ORDERSEQ').val()=="")
	{
		alert('請先點選插入行!!');
		return false
	}
	var insertIndex = parseInt($('#ORDERSEQ').val());
	insertIndex = insertIndex -1
	let datalist = $('#PickDetail').bootstrapTable('getData');
	for (let i = insertIndex ; i < datalist.length; i++) 
	{
		datalist[i].sortno = (parseInt(datalist[i].sortno) || 0) + 1;
	}
	let newRow = {
    index: insertIndex ,   // 插入後的位置 index
    sortno: insertIndex+1,                // sortno 從 3 開始
    area:"",
	partno:"",
	partdesc:"",
	sizes:"",
	qty:1,
	unit:"",
	oprice:0,
	osum:0,
	remark:"",
	flg:"N",
	area2:""
	};
	datalist.splice(insertIndex, 0, newRow);
	
	datalist.forEach((row, i) => {
		row.index = i + 1;
	});
	$('#PickDetail').bootstrapTable('load', datalist);
		
}

function GetInupt() 
{
	let apiData = {};

	$("input[name='w']").each(function () {
		let id = $(this).attr("id");   // 取 input 的 id 當 key
		let val = $(this).val();       // 取 input 的值

		// 如果是數字，轉成浮點數再保留 2 位
		if (val !== "" && !isNaN(val)) {
			val = parseFloat(val).toFixed(2);
		}

		apiData[id] = val; // 加到 JSON 裡
	});
	return apiData;
}

function SaveData(){
    if(confirm("儲存確認?"))
	{
        let apiData = GetInupt();
		let tableData = $('#PickDetail').bootstrapTable('getData');
		let payload = {
            date: $('#date').val(),
            en: $('#Beh').val(),
            form: apiData,     // 表單 input 收集的資料
            detail: tableData  // table 的資料 (不用再 JSON.stringify，$.ajax 會處理)
        };
        $.ajax({
            url: "/OT/S0002/SaveData/",
            type: 'POST',
            data: JSON.stringify(payload),
            dataType: 'json',
			contentType: "application/json; charset=utf-8",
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
                date: $('#Beh').val(),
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

$('#tab1-tab').click(function()
{
	$('#tab1-tab').tab('show');
	
})
$('#tab2-tab').click(function()
{
	$('#tab2-tab').tab('show');
	
})


function showReport(otno) {
    var formData = new FormData();
		formData.append('otno', otno);
		
	$.ajax({
            url:'/OT/S0002/showReport/',
            type: 'POST',
            contentType:"application/x-www-form-urlencoded", //傳送格式設定
			data: formData,
            processData: false,    // 不要自動轉換成 query string
            contentType: false,    // 讓瀏覽器自動設定 multipart/form-data 
			xhrFields: {
				responseType: 'blob'  // 接收二進位資料
			},
            success: function(blob) 
			{
				var url = window.URL.createObjectURL(blob);
				window.open(url, '_blank');
			},
			error: function(error) {
				console.error('API call failed:', error);
			},
            //beforeSend: unWait(), //在完成請求前執行
            //complete: Wait() // 完成送出請求後會執行
			
        });
}

//WorkOrder,Cerf,PN,PName,sum(qty) as qty ,sum(PrintWeight) as weight,sum(stockqty) stockqty,sum(stockweight) as stockweight" +
 
$('#produceData').bootstrapTable({
    columns:[ //欄位設定
        {
            field: 'operate',
            title: '列印',
            align: 'center',
            width: '3%',
			visible:true,
            formatter: function(value, row, index) {
                return `
                    <button class="btn btn-danger btn-sm delete-row">列印</button>
                `;
            },
            events: {
                'click .delete-row': function (e, value, row, index) {
                        showReport(row.puquotno); 
                }
            }
        },
		{field:'puquotno', title:'報價單號', align:'left', width:'8%', visible:true, sortable:true},
        {field:'vendno', title:'廠商代碼', align:'left', width:'8%', visible:true, sortable:true},
		{field:'vendname', title:'廠商名稱', align:'left', width:'10%', visible:true, sortable:true},
        {field:'doname', title:'承辦人', align:'left', width:'8%', visible:true, sortable:true},
        {field:'dodt', title:'承辦日期', align:'left', width:'8%', visible:true, sortable:true},
		{field:'index', title:'SN', align:'right', width:'4%', visible:false, sortable:true},
    ],
    classes:'table',
	url: "/OT/S0002/odquoth/",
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
    queryParams: function(params)
	{
		var p = {
            date: $('#date').val(),
            edate: $('#edate').val(),
            en: $('#Beh').val(),
			Cerf: $('#Cerf').val()
        };
        return p;
    },
    onDblClickRow: function (row) {
            // 當點擊大類表格某行時，調用載入中類的方法
            PickMin(row.puquotno);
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

function AddItem()
{
	$('#tab2-tab').tab('show');
	$('#mode').val('N');
	$("input[name='w']").each(function ()
	{
		$(this).val('');
	})
	//formno
	$.ajax({
            url: "/main/formno/",
            type: 'POST',
            data: {
                billno : odquotno,
				tablename : "aacvend",
				mode : $('#mode').val(),
            },
			contentType: "application/json; charset=utf-8",
            dataType: 'json',
            //async:false,
            success: function(data) {

                if(data){
					$("input[name='w']").each(function () {
						let id = $(this).attr("id");
						if (data[id] !== undefined) 
						{
							let val = data[id];
							if (!isNaN(val)) {
								val = parseFloat(val).toFixed(2);
							}
							$(this).val(val);
						}
					})
				}
            },
			complete : uonblur()
        });
}


function PickMin(odquotno)
{
	$('#tab2-tab').tab('show');
	$('#billno').val(odquotno);
	$('#mode').val('U');
	$('#PickDetail').bootstrapTable('refresh')
	$.ajax({
            url: "/OT/S0002/odquothlist/",
            type: 'POST',
            data: JSON.stringify({
                billno : odquotno,
				tablename : "aacvend",
				mode : $('#mode').val(),
            }),
			contentType: "application/json; charset=utf-8",
            dataType: 'json',
            //async:false,
            success: function(data) {

                if(data){
					$("input[name='w']").each(function () {
						let id = $(this).attr("id");
						if (data[id] !== undefined) 
						{
							let val = data[id];
							if (!isNaN(val)) {
								val = parseFloat(val).toFixed(2);
							}
							$(this).val(val);
						}
					})
				}
            },
			complete : uonblur()
        });
		
	/*
	$('#PickDetail').bootstrapTable({
    url: '/Order/O0001/produceF/',
    queryParams: function (params) {
        params.billno = odquotno;
        return params;
    },
    onLoadSuccess: function (data) {
        // data 就是伺服器回傳的 JSON 陣列
        if (data && data.length > 0) 
		{
            $('#SORTNO').val(data[0].sortno);  
        }
    }
	});*/

	
}

var rowIndex = null; 
$('#PickDetail').bootstrapTable({
    columns:[ //欄位設定
        { field: 'index', title: 'SN', align: 'center', width: 5, widthUnit:'%',visible: true, sortable: false,
                formatter: function (value, row, index) {
                    return row.index = index + 1;
                } },
		{field:'sortno', title:'NO', align:'left', width:5, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 90px;' class='lotno-input' id='" + index + "sortno' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"sortno\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{field:'area', title:'區域', align:'left', width:6, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 100px;' class='lotno-input' id='" + index + "area' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"area\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{field:'area2', title:'AreaNo', align:'left', width:6, widthUnit:'%', visible:false, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 100px;' class='lotno-input' id='" + index + "area2' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"area2\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
        {field:'partno', title:'料號', align:'left', width:6, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 120px;' class='lotno-input' id='" + index + "partno' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"partno\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }
		},
		{field:'partdesc', title:'名稱', align:'left', width:8, widthUnit:'%', visible:true, sortable:true
		,formatter: function (value, row, index) {
                    return "<input style='width: 130px;' class='lotno-input' id='" + index + "partdesc' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"partdesc\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{field:'sizes', title:'規格', align:'left', width:8, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 130px;' class='lotno-input' id='" + index + "sizes' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"sizes\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }
		},
		{field:'unit', title:'單位', align:'left', width:5, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 130px;' class='lotno-input' id='" + index + "unit' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"unit\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{field:'qty', title:'數量', align:'left', width:5, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 45px;' class='lotno-input' id='" + index + "qty' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"qty\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }
		},
		{field:'oprice', title:'單價', align:'left', width:5, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 130px;' class='lotno-input' id='" + index + "oprice' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"oprice\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{field:'osum', title:'金額', align:'left', width:5, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 60px;' class='lotno-input' id='" + index + "osum' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"osum\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }
		},
		{field:'remark', title:'備註', align:'left', width:10, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 80px;' class='lotno-input' id='" + index + "remark' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"remark\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }
		},
    ],
    classes:'table',
    url: "/OT/S0002/odquoti/",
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
            billno: $('#billno').val(),
            // 请求时向服务端传递的参数
        };
        return p;
    },
	onClickRow: function (row, $element, field) {
        
		var rowIndex = $element.data('index'); 
		$('#ORDERSEQ').val(rowIndex+1);
	
    },
    onDblClickRow: function (row, $element, field) {
		
		if(field == "area"){
			rowIndex = $element.data('index');
			Showarea(row.area);
		}
		else if(field == "partno" || field == "partdesc" ){
			rowIndex = $element.data('index');
			Showpart(row.partno);
		}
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

function Showarea(input,index,field) {
	
	$('#AreaData').bootstrapTable('refresh')
    $('#AreaModal').modal('show');
}

function Showpart(input,index,field) {
	
	$('#PartData').bootstrapTable('refresh')
    $('#PartModal').modal('show');
}

$('#PartData').bootstrapTable({
    columns:[ //欄位設定
        
        {field:'partno', title:'料號', align:'left', width:20, visible:true, sortable:true},
        {field:'partdesc', title:'品名', align:'left', width:20, visible:true, sortable:true},
		{field:'sizes', title:'規格', align:'left', width:20, visible:true, sortable:true},
		{field:'unit', title:'單位', align:'center', width:20, visible:true, sortable:true},
		{field:'loutprice', title:'售價', align:'center', width:20, visible:true, sortable:true},
		
    ],
    classes:'table',
    url: "/main/partinfo/",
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
            date : $('#date').val(),
        };
        return p;
    },
	onDblClickRow: function (row, $element, field) {
        if (rowIndex !== null) {
            // 把選中的 row.parano 回填到 PickDetail 對應列的 area 欄位
            $('#PickDetail').bootstrapTable('updateCell', {
                index: rowIndex,
                field: 'partno',
                value: row.partno
            });
			$('#PickDetail').bootstrapTable('updateCell', {
                index: rowIndex,
                field: 'partdesc',
                value: row.partdesc
            });
			$('#PickDetail').bootstrapTable('updateCell', {
                index: rowIndex,
                field: 'unit',
                value: row.unit
            });
			$('#PickDetail').bootstrapTable('updateCell', {
                index: rowIndex,
                field: 'sizes',
                value: row.sizes
            });
			$('#PickDetail').bootstrapTable('updateCell', {
                index: rowIndex,
                field: 'oprice',
                value: row.loutprice
            });
			
            rowIndex = null;
            $('#PartModal').modal('hide');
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

$('#AreaData').bootstrapTable({
    columns:[ //欄位設定
        
        {field:'parano', title:'代碼', align:'center', width:20, visible:true, sortable:true},
        {field:'pvalue', title:'區域', align:'left', width:20, visible:true, sortable:true},

    ],
    classes:'table',
    url: "/OT/S0002/areainfo/",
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
            date : $('#date').val(),
        };
        return p;
    },
	onDblClickRow: function (row, $element, field) {
        if (rowIndex !== null) {
            // 把選中的 row.parano 回填到 PickDetail 對應列的 area 欄位
            $('#PickDetail').bootstrapTable('updateCell', {
                index: rowIndex,
                field: 'area',
                value: row.pvalue
            });
			$('#PickDetail').bootstrapTable('updateCell', {
                index: rowIndex,
                field: 'area2',
                value: row.parano
            });

            rowIndex = null;
            $('#AreaModal').modal('hide');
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

function setValue(input,index,field) 
{
	var value = $(input).val();
	$('#PickDetail').bootstrapTable('updateCell', {
			index: index,       //行索引
			field: field,       //列名
			value: value 
	})
	if (field === "qty" || field === "oprice") 
	{
        var tableData = $('#PickDetail').bootstrapTable('getData'); // 全部資料
		var row = tableData[index]; // 取當前 row
		row[field] = value;
		var qty = parseFloat(row.qty) || 0;
        var oprice = parseFloat(row.oprice) || 0;
        var osum = qty * oprice;
        row.osum = osum.toFixed(2); // 保留小數 2 位
        $('#PickDetail').bootstrapTable('updateCell', {
            index: index,
            field: 'osum',
            value: row.osum
        });
    }

}
