$(function(){
    //日期設定
    $('#datetimepicker').datetimepicker({
        format: 'YYYY-MM-DD',
        defaultDate: new Date(),
        locale: moment.locale('zh-tw')
    });


    $('#btn1').click(function(){
        $('#PickDate').bootstrapTable('refresh')
    })
});

$('#btn2').click(function()
{
	$('#tab2-tab').tab('show');
	$('#ShipData').bootstrapTable('refresh')
})

$('#tab1-tab').click(function()
{
	$('#tab1-tab').tab('show');
	$('#PickDate').bootstrapTable('refresh')
})

$('#btn3').click(function()
{
	$('#tab3-tab').tab('show');
	$('#PickDate').bootstrapTable('refresh')
})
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
        {field:'TBID', title:'代碼', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
        {field:'TNAME', title:'名稱', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
    ],
    classes:'table',
    url: "/AC/A0003/TBIDList/",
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
            PickMin(row.TBID);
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

function PickMin(tbid) 
{
	$('#tab2-tab').tab('show');
	$('#TBID').val(tbid);
	//$('#MinData').modal('show');
 // 通過 AJAX 調用後端 API 獲取中類資料
        $.ajax({
            url: '/AC/A0003/PickMin/', // 替換為實際 API 路徑
            type: 'POST',
            data: { tbid: tbid },
            success: function (data) {
                $('#PickMin').bootstrapTable('load', data); // 將數據加載到中類表格
            }
        });
}

function PickDetail(seqno,itemname,seqno) 
{
	$('#seqno').val(seqno);
	$('#itemname').val(itemname);
	$('#tab3-tab').tab('show');

	$.ajax({
		url: '/AC/A0003/PickDetail/', // 替換為實際 API 路徑
		type: 'POST',
		data: { seqno : seqno,tbid : $('#TBID').val() },
		success: function (data) {
			$('#PickDetail').bootstrapTable('load', data); // 將數據加載到中類表格
		}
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

function Add2() 
{
	//parseInt(seqnum, 10)
	var seqnum = $('#ORDERSEQ').val()
	if (seqnum !== null && !isNaN(seqnum) && seqnum.trim() !== "") 
	{
		var rows = $('#PickMin').bootstrapTable('getData');
		var newRow = {
		index : parseInt(seqnum,10)+1,
		ORDERSEQ : parseInt(seqnum,10)+1, // 自訂欄位和內容
		ITEMNAME : "",
		SEQNO: "",
		MSTATUS:"N"
		};

		// 在第3筆（索引2）插入新資料
		rows.splice(seqnum, 0, newRow); 
		$('#PickMin').bootstrapTable('load', rows);
	} 
	else 
	{
		alert('請先點選插入的序號!!')
	}
}

function Add3() 
{
	var seqnum = $('#SORTNO').val()
	if (seqnum !== null && !isNaN(seqnum) && seqnum.trim() !== "") 
	{
		var rows = $('#PickDetail').bootstrapTable('getData');
		var newRow = {
		index : parseInt(seqnum,10)+1,
		SORTNO : parseInt(seqnum,10)+1, // 自訂欄位和內容
		ACNO : "",
		OSEQNO: $('#seqno').val(),
		STATUS:"N"
		};

		// 在第3筆（索引2）插入新資料
		rows.splice(seqnum, 0, newRow); 
		$('#PickDetail').bootstrapTable('load', rows);
	} 
	else 
	{
		alert('請先點選插入的序號!!')
	}


	
}
function Save2() 
{
	if(confirm( " 確認存檔?")){
        json = (JSON.stringify($('#PickMin').bootstrapTable('getData')));
		//alert(json)
        $.ajax({
            url: "/AC/A0003/aacrptzch/",
            type: 'POST',
            data: {
                tbid: $('#TBID').val(),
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

$('#PickMin').bootstrapTable({
    columns:[ //欄位設定
        { field: 'index', title: 'SN', align: 'center', width: 5, widthUnit:'%',visible: true, sortable: false,
                formatter: function (value, row, index) {
                    return row.index = index + 1;
                } },
		{field:'ORDERSEQ', title:'序號', align:'left', width:10, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 30px;' class='lotno-input' id='" + index + "ORDERSEQ' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"ORDERSEQ\",\"PickMin\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }
		
		},
        {field:'ITEMNAME', title:'名稱', align:'left', width:10, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 220px;' class='lotno-input' id='" + index + "ITEMNAME' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"ITEMNAME\",\"PickMin\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }
		},
		{field:'SEQNO', title:'KeyID', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
		{field:'MSTATUS', title:'狀態', align:'left', width:5, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 60px;' class='lotno-input' id='" + index + "MSTATUS' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"MSTATUS\",\"PickMin\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
    ],
    classes:'table',
    url: "/AC/A0003/PickMin/",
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
            tbid: $('#TBID').val(),
            // 请求时向服务端传递的参数
        };
        return p;
    },onClickRow:function(row)
	{
		$('#ORDERSEQ').val(row.index)
	},
    onDblClickRow: function (row) {
            // 當點擊大類表格某行時，調用載入中類的方法
        $('#ORDERSEQ').val('')
		PickDetail(row.ORDERSEQ,row.ITEMNAME,row.SEQNO);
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

function AcnoEnter(event, input,index)
{
	if(event.key=='Enter')
	{
		//$('#ACNOData').bootstrapTable('refreshOptions'); 
		const acnoValue = input.value.trim(); // 获取输入的 ACNO 值
		$('#ACNOData').bootstrapTable('refreshOptions', {
					url: '/AC/A0003/ACNO/',
					queryParams: function (params) {
						params.acno = acnoValue; // 添加 ACNO 参数
						return params;
				}
			});
		PickShow();
		$('#aindex').val(index);
	}
}

function PickShow() {
    $('#exampleModal').modal('show'); // 显示模态框
    $('#ACNOData').bootstrapTable('refresh'); // 刷新表格
}

$('#ACNOData').bootstrapTable({
    columns:[ //欄位設定
        { field: 'index', title: 'SN', align: 'center', width: 5, widthUnit:'%',visible: true, sortable: false,
                formatter: function (value, row, index) {
                    return row.index = index + 1;
                } },
		
		{field:'ACNO', title:'會科', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
        {field:'ACNAME', title:'會科名稱', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
		
    ],
    classes:'table',
    url: "/AC/A0003/ACNO/",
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
        
		if( row.ACNO !="")
		{
			$('#PickDetail').bootstrapTable('updateCell', {
				index: $('#aindex').val(),       //行索引
				field: "ACNO",       //列名
				value: row.ACNO
			})
			$('#PickDetail').bootstrapTable('updateCell', {
				index: $('#aindex').val(),       //行索引
				field: "ACNAME",       //列名
				value: row.ACNAME
			})
			$('#exampleModal').modal('hide'); 
		}
    },   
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


function uonblur(){
    console.log($(this));
}

$('#PickDetail').bootstrapTable({
    columns:[ //欄位設定
        { field: 'index', title: 'SN', align: 'center', width: 5, widthUnit:'%',visible: true, sortable: false,
                formatter: function (value, row, index) {
                    return row.index = index + 1;
                } },
		{field:'SORTNO', title:'序號', align:'left', width:5, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 40px;' class='lotno-input' id='" + index + "SORTNO' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"SORTNO\",\"PickDetail\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{field:'ACNO', title:'會科', align:'left', width:6, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 90px;' class='lotno-input' onkeydown='AcnoEnter(event, this,"+index+")' id='" + index + "ACNO' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"ACNO\",\"PickDetail\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
        {field:'ACNAME', title:'會科名稱', align:'left', width:15, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 240px;' class='lotno-input' id='" + index + "ACNAME' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"ACNAME\",\"PickDetail\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }
		},
		{field:'OSEQNO', title:'KeyID', align:'left', width:15, widthUnit:'%', visible:true, sortable:true},
		{field:'STATUS', title:'狀態', align:'left', width:4, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 45px;' class='lotno-input' id='" + index + "STATUS' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"STATUS\",\"PickDetail\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }
		},
    ],
    classes:'table',
    url: "/AC/A0003/PickDetail/",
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
            tbid: $('#TBID').val(),
			seqno: $('#seqno').val(),
            // 请求时向服务端传递的参数
        };
        return p;
    },
    onDblClickRow: function (row) {
            // 當點擊大類表格某行時，調用載入中類的方法
        $('#ORDERSEQ').val('')
		PickDetail(row.ORDERSEQ,row.ITEMNAME,row.SEQNO);
    },onClickRow:function(row)
	{
		$('#SORTNO').val(row.index);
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

function download(content, fileName, contentType) {
    var a = document.createElement("a");
    var file = new Blob([content], {type: contentType});
    a.href = URL.createObjectURL(file);
    a.download = fileName;
    a.click();
}


function printPickinfo(){
    var cc =document.getElementById('sel1')
	var dd =document.getElementById('date')
	//alert(dd.value +' ' + cc.value)
    window.open('http://192.168.66.172/result?type=pickup&sdate='+dd.value+'&place='+cc.value);
               
}

