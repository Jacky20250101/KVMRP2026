$(function(){
    //日期設定
    $('#datetimepicker').datetimepicker({
        format: 'YYYY-MM-DD',
        defaultDate: moment().subtract(90, 'days'),
        locale: moment.locale('zh-tw')
    });
    $('#datetimepicker_end').datetimepicker({
        format: 'YYYY-MM-DD',
        defaultDate: new Date(),
        locale: moment.locale('zh-tw')
    });
    
});

$('#btn1').click(function(){
    $('#tab1-tab').tab('show');
    $('#PickDate').bootstrapTable('refresh')
})
	


$('#btn2').click(function(){
	
    $.ajax({
		url: '/OT/S0001/Report/', // 替換為實際 API 路徑
		type: 'POST',
		data: {  },
		success: function (data) {
			alert(data.resp)
		}
	});
	
})

$('#btn3').click(function(){
	 window.open('/OT/S0001/ReportLab/', '_blank');
    /*
	$.ajax({
		url: '/OT/S0001/ReportLab/', // 替換為實際 API 路徑
		type: 'POST',
		data: {"date":"" },
		xhrFields: {responseType: 'blob'},
		success: function (data) {
			var url = window.URL.createObjectURL(blob);
        
			window.open(url, '_blank');
		},
		error: function(err){
			alert("PDF 產生失敗");
		}
	});*/
	
})


function cellStyle(value, row, index) {
    if (value == "Y"){
        return {classes:"text-danger"}
    }
    return{classes:""}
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


function uonblur(){
    console.log($(this));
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

