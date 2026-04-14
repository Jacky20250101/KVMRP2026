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
            PickMin(row.userno);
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

function PickMin(userno) 
{
	$('#tab2-tab').tab('show');
	//$('#actpdesc').val(actpdesc);
	//$('#dctype').val(dctype);

    // 設定 select 的值
    // 設定 select 的值
	$('#mode').val('1');
	
	//$('#MinData').modal('show');
    //通過 AJAX 調用後端 API 獲取中類資料
        $.ajax({
            url: '/SYS/SY001/Useredit/', // 替換為實際 API 路徑
            type: 'POST',
            data: { userno: userno },
            success: function (data) 
			{
                var val=0
				if (data[0] != null && data[0].disabled)
					val =1
				$('#userno').val(data[0].userno) // 將數據加載到中類表格
				$('#lname').val(data[0].lname) // 將數據加載到中類表格
				$('#employeeno').val(data[0].employeeno) // 將數據加載到中類表格
				$('#susedate').val(data[0].susedate) // 將數據加載到中類表格
				$('#eusedate').val(data[0].eusedate) // 將數據加載到中類表格
				$("#disabled").val(val)
				$('#offtel').val(data[0].offtel) 
				$('#movetel').val(data[0].movetel);
				$('#Email').val(data[0].Email);
				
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

function getCsrfTokenFromForm() {
    return document.querySelector('input[name="csrfmiddlewaretoken"]').value;
}

function Saveit() 
{
	if(confirm( " 確認存檔?"))
	{
		if( $("#userno").val()=="" )
		{
			alert('帳號空白!!')
			return false;
		}
		if( $("#lname").val()=="" )
		{
			alert('姓名空白!!')
			return false;
		}
		if($("#mode").val()=="0" && $("#password").val()=="" )
		{
			alert('密碼空白!!')
			return false;
		}
		var formData = {
            mode: $("#mode").val(),
			userno: $("#userno").val(),
            lname: $("#lname").val(),
            employeeno: $("#employeeno").val(),
            susedate: $("#susedate").val(),
            eusedate: $("#eusedate").val(),
            disabled: $("#disabled").val(),
            deptno: $("#deptno").val(),
            offtel: $("#offtel").val(),
            movetel: $("#movetel").val(),
			pwd: $("#password").val(),
			Email: $("#Email").val()
        };
		//alert(json)
        $.ajax({
            url: "/SYS/SY001/Saveit/",
            type: 'POST',
			headers: {
				"X-CSRFToken": getCsrfTokenFromForm()
			},
            data: JSON.stringify(formData),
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

