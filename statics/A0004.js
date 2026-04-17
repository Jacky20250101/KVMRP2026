$(function(){
    //日期設定
    $('#datetimepicker').datetimepicker({
        format: 'YYYY-MM-DD',
        defaultDate: new Date(),
        locale: moment.locale('zh-tw')
    });


	$('#PickDate').bootstrapTable('refresh')
    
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
    $('#PickDate').bootstrapTable('refresh')
})
	
$('#btn2').click(function()
{
	$('#tab2-tab').tab('show');
	$('#ShipData').bootstrapTable('refresh')
})

$('#tab1-tab').click(function()
{
	$('#tab1-tab').tab('show');
})

$('#tab3-tab').click(function()
{
	$('#tab3-tab').tab('show');
})

$('#tab2-tab').click(function()
{
	$('#tab2-tab').tab('show');
})


function cellStyle(value, row, index) {
    if (value == "Y"){
        return {classes:"text-danger"}
    }
    return{classes:""}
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



$('#PickDate').bootstrapTable({
    columns:[ //欄位設定
        {field:'cpno', title:'傳票單號', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
        {field:'pdebit', title:'借方金額', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
		{field:'pcredit', title:'貸方金額', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
        {field:'remark', title:'備註', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
		{field:'dodt', title:'傳票日期', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
    ],
    classes:'table',
    url: "/AC/A0004/ACPPList/",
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
    toolbar : "#btnMain",//加入按鈕群組
    queryParams: function(params){
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
        };
        return p;
    },
    onDblClickRow: function (row) {
            // 當點擊大類表格某行時，調用載入中類的方法
            PickMin(row.cpno,row.pdebit,row.pcredit,row.remark,row.dodt);
    },onClickRow: function (row) {
            // 當點擊大類表格某行時，調用載入中類的方法
            $('#ORDERnum').val(row.index)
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

function Additem(cpnum,pdebit,pcredit,remark,cdate) 
{
	const today = new Date().toISOString().split('T')[0];
	$('#tab2-tab').tab('show');
    $.ajax({
        url: "/main/formno/",
        type: "POST",
        data: {"formno" : "CPNO"},
        dataType: "json",
        success: function(data){
            $('#CPNO').val(data.seqno);
        }
    });
    $('#mode').val('0');
    var cplist = [];

    for(let i=1;i<=10;i++)
    {
        var newRow = {
            sortno: i ,
            acno: "",
            acname: "",
            dctype: "",
            dcname: "",
            pdebit: 0,
            pcredit: 0,
            Remark: "",
			seqno : 0,
			MSTATUS:"N"
        };
        cplist.push(newRow)
    }
    $('#PickMin').bootstrapTable('load', cplist);
    //$('#PickMin').bootstrapTable('refresh');
}

function Add2() 
{
	if ($('#ORDERSEQ').val() === "") {
    MessageInfo.show('請選擇插入那一筆');
    return;
	}

	// 1. 取得目標位置與現有資料
	var targetPos = parseInt($('#ORDERSEQ').val()); // 假設使用者輸入 3
	var $table = $('#PickMin');
	var cplist = $table.bootstrapTable('getData');

	// 2. 建立新資料物件
	var newRow = {
		sortno: targetPos, // 暫時給它目標位置
		acno: "",
		acname: "",
		dctype: "1", // 建議給預設值，例如 '1' (借)
		dcname: "借",
		pdebit: 0,
		pcredit: 0,
		Remark: "",
		seqno: 0,
		MSTATUS: "N" // 標記為新資料
	};

	// 3. 使用 splice 插入到陣列指定位置 (targetPos - 1 是因為陣列從 0 開始)
	// 如果 targetPos 是 3，代表要插入在索引 2 的位置
	cplist.splice(targetPos - 1, 0, newRow);

	// 4. 【核心】重新編號 sortno (重新排序所有項目的序號)
	cplist.forEach(function(item, index) {
		item.sortno = index + 1; // 讓序號永遠保持 1, 2, 3, 4...
	});

	// 5. 重新載入資料並重新排序
	// 先載入資料
	$table.bootstrapTable('load', cplist);

	// 如果表格有設定 sortName，強制執行一次排序確保畫面正確
	$table.bootstrapTable('refreshOptions', {
		sortName: 'sortno',
		sortOrder: 'asc'
	});

	MessageInfo.show('已插入第 ' + targetPos + ' 筆');
}

function Delitem() 
{
	var seqInput = $('#ORDERSEQ').val();
	if (seqInput === "") {
		MessageInfo.show('請選擇刪除那一筆');
		return;
	}

	var $table = $('#PickMin');
	var index = parseInt(seqInput) - 1; // 轉為陣列索引 (0-based)
	var rows = $table.bootstrapTable('getData');
	var row = rows[index];
	if (!row) {
		MessageInfo.show('找不到該筆資料');
		return;
	}
	if (row['MSTATUS'] !== "N") {
		row['MSTATUS'] = "D"; // 自訂一個狀態，後端看到 N_DELETE 直接跳過不處理
	} else {
		row['MSTATUS'] = "N_DELETE"; // 正式標記為刪除
	}
	
	// 1. 取得目標位置與現有資料
	var targetPos = parseInt($('#ORDERSEQ').val()); // 假設使用者輸入 3
	var $table = $('#PickMin');
	var cplist = $table.bootstrapTable('getData');
	var row = rows[index];
	// 2. 建立新資料物件
	row['MSTATUS']='D'
	$table.bootstrapTable('updateRow', {
        index: index,
        row: row,
        replace: true, // 確保資料完全替換
        reinit: false  // 🌟 重要：保持 DOM 穩定
    });

	//使用 bootstrapTable 內建的 hideRow，它只會讓 tr 變成 display: none，數據還在
	$table.bootstrapTable('hideRow', {
		index: index
	});

	MessageInfo.show('已刪除第 ' + seqInput + ' 筆 (待存檔)');

	// 5. 重新計算總計 (因為刪除了一筆，借貸總額會變)
	if (typeof refreshTotalSum === 'function') {
		refreshTotalSum();
	}


}

function PickMin(cpnum,pdebit,pcredit,remark,cdate) 
{
	$('#tab2-tab').tab('show');
    $('#mode').val('1');
    $('#CPNO').val(cpnum);
	$('#cpdate').val(cdate);
	$('#pdebit').val(pdebit);
	$('#pcredit').val(pcredit);
	$('#remark').val(remark);
	//$('#MinData').modal('show');
 // 通過 AJAX 調用後端 API 獲取中類資料
        $.ajax({
            url: '/AC/A0004/PickMin/', // 替換為實際 API 路徑
            type: 'POST',
            data: { cpnum: cpnum },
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
		url: '/AC/A0004/PickDetail/', // 替換為實際 API 路徑
		type: 'POST',
		data: { seqno : seqno,tbid : $('#TBID').val() },
		success: function (data) {
			$('#PickDetail').bootstrapTable('load', data); // 將數據加載到中類表格
		}
	});
}

function setValue(input, index, field, TName) {
    var value = $(input).val();
    var $table = $('#' + TName);
    var rows = $table.bootstrapTable('getData');
    var row = rows[index];

    if (!row) return;
	if (field =="pcredit")
	{
		var pval = $('#pdebit'+index).val();
		if (pval>0 && value>0)
		{
			MessageInfo.show('借項金額也大於0 會清除!!');
			row["pdebit"] = 0;
		}
	}
	else if(field =="pdebit")
	{
		var pval = $('#pcredit'+index).val();
		if (pval>0 && value>0)
		{
			MessageInfo.show('貸項金額也大於0 會清除!!');
			row["pcredit"] = 0;
		}
	}

    // 處理修改狀態 (MSTATUS 或 STATUS)
    const statusField = (TName === "PickMin") ? "MSTATUS" : "STATUS";
    if (row[statusField] !== "N") {
        row[statusField] = "U";
    }    

    // 更新當前欄位值到 Model
    row[field] = value;

    // 使用 updateCell 但不重繪 (reinit: false)，保持輸入流暢
    $table.bootstrapTable('updateRow', {
        index: index,
        row: row,
        replace: true, // 確保資料完全替換
        reinit: false  // 🌟 重要：保持 DOM 穩定
    });

    // 計算加總
    if (TName === "PickMin" && (field === 'pdebit' || field === 'pcredit')) {
        refreshTotalSum();
    }
}



function Add21() 
{
	//parseInt(seqnum, 10)
	var rows = $('#PickMin').bootstrapTable('getData');
    var seqnum =0
    if (rows.length === 0)
        seqnum =1
    else
    {
        var seqn = $('#ORDERnum').val()
        if (!seqn ) {
            alert('請先點選插入的序號!!')
            return false;
        }
        seqnum = $('#ORDERnum').val()
    }

	if (seqnum )
	{
		var newRow = {
		sortno : parseInt(seqnum,10)+1,
		acno : "",
		acname : "",
		dctype: "",
		dcname:"",
            pdebit:0,
            pcredit:0,
            Remark:""
		};
		// 在第3筆（索引2）插入新資料
		rows.splice(seqnum, 0, newRow); 
		$('#PickMin').bootstrapTable('load', rows);
        //$('#PickMin').bootstrapTable('refresh');
	} 

}

function DelitemP()
{
	
    if(confirm( " 確認刪除傳票?")){
        		//alert(json)
        $.ajax({
            url: "/AC/A0004/Delitem/",
            type: 'POST',
            data: {
                cpno: $('#CPNO').val(),
				cpdate: $('#CPDATE').val(),
				remark: $('#remark').val(),
				pdebit: $('#pdebit').val(),
				pcredit: $('#pcredit').val(),
                mode: "D",
            },
            dataType: 'json',
            //async:false,
            success: function(data) {
                //unWait()
                //$('#scan').bootstrapTable('refresh');
                MessageInfo.show(data.message);
            },
            //beforeSend: unWait(), //在完成請求前執行
            //complete: Wait() // 完成送出請求後會執行
			complete : uonblur()
        });
    }
	
}

function Saveit() 
{
	if(confirm( " 確認存檔?"))
    {
        var msgval=""
        let pdamt =$('#pdebit').val()
        let pcamt =$('#pcredit').val()
        if (parseFloat(pdamt)!=parseFloat(pcamt))
        {
            msgval =" ***借貸總額不符***";
        }
        json = (JSON.stringify($('#PickMin').bootstrapTable('getData')));
		//alert(json)
        $.ajax({
            url: "/AC/A0004/Saveit/",
            type: 'POST',
            data: {
                cpno: $('#CPNO').val(),
				cpdate: $('#CPDATE').val(),
				remark: $('#remark').val(),
				pdebit: $('#pdebit').val(),
				pcredit: $('#pcredit').val(),
                mode: $('#mode').val(),
                data : json
            },
            dataType: 'json',
            //async:false,
            success: function(data) {
                //unWait()
                //$('#scan').bootstrapTable('refresh');
                MessageInfo.show(data.message + msgval);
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
            url: "/AC/A0004/aacrptzci/",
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

function ToPDF(){
    if (!confirm("產生PDF報表？")) return;

    var cpno    = $('#CPNO').val();
    if(cpno==="")
        {
            MessageInfo.show('傳票單號空白!!')
            return;
        }

    // 切換到 tab2 並顯示載入中
    $('#tab3-tab').tab('show');          // Bootstrap tab 切換（依你的 tab id 調整）
    $('#pdf-empty').hide();
    $('#pdf-container').hide();
    $('#pdf-loading').show();

    // ── 關鍵：用 XMLHttpRequest 接收 blob ──────────────────
    var xhr = new XMLHttpRequest();
    xhr.open('POST', '/AC/A0004/export_pdf/', true);
    xhr.setRequestHeader('X-CSRFToken', getCookie('csrftoken'));
    xhr.setRequestHeader('Content-Type', 'application/x-www-form-urlencoded');
    xhr.responseType = 'blob';          // ★ 告訴瀏覽器回應是二進位

    xhr.onload = function () {
        $('#pdf-loading').hide();

        if (xhr.status === 200) {
            var blob    = xhr.response;                         // PDF blob
            var blobUrl = URL.createObjectURL(blob);            // 產生暫時 URL

            // 釋放舊的 blob URL（避免記憶體洩漏）
            var oldSrc = $('#pdf-frame').attr('src');
            if (oldSrc && oldSrc.startsWith('blob:')) {
                URL.revokeObjectURL(oldSrc);
            }

            $('#pdf-frame').attr('src', blobUrl);               // 塞入 iframe
            $('#pdf-container').show();

        } else if (xhr.status === 204) {
            $('#pdf-empty').text('查無資料').show();
        } else {
            $('#pdf-empty').text('報表產生失敗，請稍後再試').show();
            console.error('PDF error:', xhr.status);
        }
    };

    xhr.onerror = function () {
        $('#pdf-loading').hide();
        $('#pdf-empty').show();
        console.error('PDF request failed');
    };

    // POST body
    xhr.send('cpno=' + encodeURIComponent(cpno));
}

function getCookie(name) {
    var cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        document.cookie.split(';').forEach(function (c) {
            c = c.trim();
            if (c.startsWith(name + '=')) {
                cookieValue = decodeURIComponent(c.slice(name.length + 1));
            }
        });
    }
    return cookieValue;
}


function acnoKeyDown(e, obj, index) {

    if (e.key === "Enter") {

        let acno = obj.value.trim();

        if (acno.length > 3) {
            let resp =getACname(acno, index);
				
        }
    }
}

function pjnoKeyDown(e, obj, index) 
{

    if (e.key === "Enter") {
		e.preventDefault(); // 阻止預設行為

        let acno = obj.value.trim();

        if (acno.length >= 2) {
            let resp = getPJname(acno, index);

        }
    }
}

function getPJname(acno, index) {

    $.ajax({
        url: '/API/getpjname/',
        type: 'POST',
        data: { acno: acno },
        success: function (res) {

            // 假設回傳 { acname: '現金' }
            let allData = $('#PickMin').bootstrapTable('getData');
            let row = allData[index];

            if (!res) {
				MessageInfo.show(acno +'查無專案!!');
				return}; // 防呆：確保 index 有對應到資料

            // 2. 修正語法：賦值要用 = 號
            // row 會保留原本沒被修改的 column (如金額、備註等)
            row.projectno = res.acno;
            row.projectname = res.acname;

            // 3. 更新表格（這會觸發 UI 重繪該行）
            $('#PickMin').bootstrapTable('updateRow', {
                index: index,
                row: row,
                replace: true // 建議加上 replace，確保完全覆蓋舊物件
            });
			setTimeout(() => {
                $('#Remark' + index).focus().select(); // 自動跳下一格
            }, 100);

			
        },
        error: function () {
			MessageInfo.show(acno +'查無專案!!');

        }
    });

}

function getACname(pjNo, index) {

    $.ajax({
        url: '/API/getacno/',
        type: 'POST',
        data: { acno: pjNo },
        success: function (res) {

            // 假設回傳 { acname: '現金' }
            let allData = $('#PickMin').bootstrapTable('getData');
            let row = allData[index];

            if (!res) {
				MessageInfo.show(pjNo +'查無會科!!');
				return}; // 防呆：確保 index 有對應到資料

            // 2. 修正語法：賦值要用 = 號
            // row 會保留原本沒被修改的 column (如金額、備註等)
            row.acno = res.acno;
            row.acname = res.acname;
            row.dctype = res.actpno;

            // 3. 更新表格（這會觸發 UI 重繪該行）
            $('#PickMin').bootstrapTable('updateRow', {
                index: index,
                row: row,
                replace: true // 建議加上 replace，確保完全覆蓋舊物件
            });
			setTimeout(() => {
                $('#projectno' + index).focus().select(); // 自動跳下一格
            }, 100);
			
        },
        error: function () {
            MessageInfo.show(pjNo +'查無會科!!');
        }
    });
}

		
$('#PickMin').bootstrapTable({
    columns:[ //欄位設定
        { field: 'sortno', title: 'SN', align: 'center', width: 5, widthUnit:'%',visible: true, sortable: false,
                formatter: function (value, row, index) {
                    return row.index = index + 1;
                } },
		{field:'acno', title:'會科', align:'left', width:8, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 65px;' class='lotno-input' id='acno" + index + "' data-index='" + index + "' type='text' onkeydown='acnoKeyDown(event,this," + index + ")' onblur='setValue(this," + index + ",\"acno\",\"PickMin\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }
		
		},
        {field:'acname', title:'名稱', align:'left', width:17, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 180px;' class='lotno-input' id='acname" + index + "' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"acname\",\"PickMin\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }
		},
		
		{field:'projectno', title:'專案id', align:'left', width:6, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 90px;' class='lotno-input' id='projectno" + index + "' data-index='" + index + "' type='text' onkeydown='pjnoKeyDown(event,this," + index + ")' onblur='setValue(this," + index + ",\"projectno\",\"PickMin\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }
		},
		{field:'projectname', title:'專案', align:'left', width:12, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 180px;' class='lotno-input' id='projectname" + index + "' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"projectname\",\"PickMin\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }
		},
		{field:'Remark', title:'摘要', align:'left', width:20, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 340px;' class='lotno-input' id='Remark" + index + "' data-index='" + index + "' type='text' onkeydown='jumpToNextRow(event, \"#pdebit" + index + "\")' onblur='setValue(this," + index + ",\"Remark\",\"PickMin\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }
		},
		{field:'dctype', title:'借貸', align:'left', width:4, widthUnit:'%', visible:true, sortable:true,
		formatter: function(value, row, index) {
			var resp = "<select class='form-select form-select-sm' id='dctype" + index + "' onkeydown='jumpToNextRow(event, \"#pdebit"+ index + "\")' " +
					   "onchange='setValue(this, " + index + ", \"dctype\", \"PickMin\"); jumpToRow(event, this, " + index + ");'>" +
					   "<option value='1'" + (value === '1' ? ' selected' : '') + ">借</option>" +
					   "<option value='2'" + (value === '2' ? ' selected' : '') + ">貸</option>" +
					   "</select>";
			return resp;
		}},
		{field:'pdebit', title:'借方金額', align:'left', width:9, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 85px;' class='lotno-input' id='pdebit" + index + "' data-index='" + index + "' type='text' onkeydown='jumpToNextRow(event, \"#pcredit" + index + "\")' onblur='setValue(this," + index + ",\"pdebit\",\"PickMin\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }
		},
		{field:'pcredit', title:'貸方金額', align:'left', width:9, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 85px;' class='lotno-input' id='pcredit" + index + "' data-index='" + index + "' type='text' onkeydown='jumpToNextRow(event, \"#acno" + (index+1) + "\")' onblur='setValue(this," + index + ",\"pcredit\",\"PickMin\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }
		},
		{field:'MSTATUS', title:'flg', align:'left', width:9, widthUnit:'%', visible:false, sortable:true,

		},
		{field:'seqno', title:'seqno', align:'left', width:9, widthUnit:'%', visible:false, sortable:true,

		}
    ],
    classes:'table',
    url: "/AC/A0004/PickMin/",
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
    },onClickRow:function(row)
	{
		$('#ORDERSEQ').val(row.index)
	},
    onDblClickRow: function (row, $element, field)
    {

        if(field ==="acno" || field ==="acname")
		    PickShow(row.acno,row.index);
		else if(field ==="projectno" )
		    PickPJname(row.projectno,row.index);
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

function jumpToRow(e, input,index) {

    if (e && e.preventDefault) e.preventDefault();

    // 取得當前選中的值 (1:借, 2:貸)
    // 注意：input 是 DOM 物件，必須用 $(input) 包起來才能用 .val()
    let selectedValue = $(input).val(); 
    let nextInput;

    if (selectedValue === "2") {
        nextInput = $('#pcredit' + index); // 跳到同行的「貸方金額」
    } else if(selectedValue==="1"){
        nextInput = $('#pdebit' + index);  // 跳到同行的「借方金額」
    }else{
		nextInput=$('#pdebit'+index); 
		
	}

    // 延遲 50ms 執行，避開 bootstrapTable updateCell 的重繪時間差
    if (nextInput.length > 0) {
        setTimeout(() => {
            nextInput.focus().select();
        }, 50);
    }    
}

function setValue01(input, index, field, TName) {
    const $table = $('#' + TName);
    const $input = $(input);
	if (!input || !$(input).length) return; // 👈 防止 input 已經不存在時報錯
    const value = $input.val();
    
    // 取得 Model
    const allData = $table.bootstrapTable('getData');
    const row = allData[index];
    if (!row) return;

    // 將輸入值轉為數字，避免 NaN 造成的邏輯錯誤
    const numValue = parseFloat(value) || 0;

    // 2. 處理「借貸互斥」邏輯
    if (field === "pcredit" && numValue > 0) {
        if ((parseFloat(row.pdebit) || 0) > 0) {
            MessageInfo.show('借項金額大於 0，系統已自動清除！');
            row.pdebit = 0;              
            $('#pdebit' + index).val(0); // 同步 UI
        }
    } else if (field === "pdebit" && numValue > 0) {
        if ((parseFloat(row.pcredit) || 0) > 0) {
            MessageInfo.show('貸項金額大於 0，系統已自動清除！');
            row.pcredit = 0;              
            $('#pcredit' + index).val(0); // 同步 UI
        }
    }

    // 3. 處理「修改狀態」
    const statusField = (TName === "PickMin") ? "MSTATUS" : "STATUS";
    if (row[statusField] !== "N") {
        row[statusField] = "U";
    }

    // 4. 更新當前值 (如果是金額，存入數字型態；其餘存字串)
    row[field] = (field === 'pdebit' || field === 'pcredit') ? numValue : value;

    // 5. 執行 Row 更新
    $table.bootstrapTable('updateRow', {
        index: index,
        row: row,
        replace: true,
        reinit: false // 保持 DOM 穩定，不影響 Enter 跳轉
    });

    // 6. 計算加總
    if (TName === "PickMin" && (field === 'pdebit' || field === 'pcredit')) {
        // 稍微延遲確保數據寫入 Model 後再計算
        setTimeout(() => {
            if (typeof refreshTotalSum === 'function') refreshTotalSum();
        }, 50);
    }
}


function jumpToNextRow(e, nextrow) 
{
    //MessageInfo.show(nextrow)
	if (e.key === "Enter") {
		setTimeout(() => {
                $(nextrow).focus().select(); // 自動跳下一格
            }, 100);
    }
}



var acheader =[ //欄位設定
        { field: 'index', title: 'SN', align: 'center', width: 5, widthUnit:'%',visible: true, sortable: false,
                formatter: function (value, row, index) {
                    return row.index = index + 1;
                } },
		{field:'ACNO', title:'會科', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
        {field:'ACNAME', title:'會科名稱', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
        {field:'dctype', title:'代碼', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
        {field:'dcname', title:'借貸', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
		
    ]
var pjheader =[ //欄位設定
        { field: 'index', title: 'SN', align: 'center', width: 5, widthUnit:'%',visible: true, sortable: false,
                formatter: function (value, row, index) {
                    return row.index = index + 1;
                } },
		{field:'ACNO', title:'編號', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
        {field:'ACNAME', title:'專案名稱', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
		
    ]
	

function PickShow(acno,index)
{
    if(index >=1)
    {
        $('#exampleModal').modal('show'); // 显示模态框
		$('#stype').val("")
		$('#ACNOData').bootstrapTable('refreshOptions', {
        url: '/AC/A0004/ACNO/',
		columns: acheader, // 使用 btn1 的列配置
		});
		
        $('#ACNOData').bootstrapTable('refresh'); // 刷新表格
        $('#aindex').val(index-1);
    }
}
function PickPJname(acno,index)
{
    if(index >=1)
    {
        $('#exampleModal').modal('show'); // 显示模态框
		$('#stype').val("1")
		$('#ACNOData').bootstrapTable('refreshOptions', {
        url: '/AC/A0004/ACNO/',
		columns: pjheader, // 使用 btn1 的列配置
		});
		
        $('#ACNOData').bootstrapTable('refresh'); // 刷新表格
        $('#aindex').val(index-1);
    }
}

function refreshTotalSum() {
    // 1. 取得表格目前所有的資料
    let data = $('#PickMin').bootstrapTable('getData');
    
    let totalDebit = 0;
    let totalCredit = 0;

    // 2. 遍歷並累加 (處理空值與非數字)
    $.each(data, function (i, row) 
    {
        if (row.MSTATUS !="D")
        {
            let d = parseFloat(row.pdebit) || 0;
            let c = parseFloat(row.pcredit) || 0;
            totalDebit += d;
            totalCredit += c;
        }
    });

    // 3. 更新到頁面上方的欄位 (假設 ID 是 pdebit 和 pcredit)
    // 使用 toLocaleString() 可以加上千分位，若不需要則直接賦值
    $('#pdebit').val(totalDebit); 
    $('#pcredit').val(totalCredit);

    // 4. (選填) 檢查是否平衡，若不平衡可以改變顏色提醒
    if (totalDebit !== totalCredit) {
        $('#pdebit, #pcredit').css('color', 'red');
    } else {
        $('#pdebit, #pcredit').css('color', 'green');
    }
}

$('#ACNOData').bootstrapTable({
    columns:[ //欄位設定
        { field: 'index', title: 'SN', align: 'center', width: 5, widthUnit:'%',visible: true, sortable: false,
                formatter: function (value, row, index) {
                    return row.index = index + 1;
                } },
		{field:'ACNO', title:'會科', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
        {field:'ACNAME', title:'會科名稱', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
        {field:'dctype', title:'代碼', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
        {field:'dcname', title:'借貸', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
		
    ],
    classes:'table',
    url: "/AC/A0004/ACNO/",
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
            stype:$('#stype').val()
        };
        return p;
    },
    onDblClickRow: function (row) {
        var targetIndex = parseInt($('#aindex').val());
    var allData = $('#PickMin').bootstrapTable('getData');
    var prow = allData[targetIndex];
    
    // 取得開窗類型：空字串為會科，"1" 為專案
    var windowType = $('#stype').val(); 

    if (!prow) return;

    var isUpdated = false;

    if (windowType === "" && row.ACNO !== "") {
        // --- 處理會科回傳 ---
        prow.acno = row.ACNO;
        prow.acname = row.ACNAME;
        prow.dctype = row.dctype;
        
        // 手動更新畫面的 Input (因為 reinit: false)
        $('#acno' + targetIndex).val(row.ACNO);
        $('#acname' + targetIndex).val(row.ACNAME);
        $('#dctype' + targetIndex).val(row.dctype);
        
        isUpdated = true;
    } 
    else if (windowType === "1" && row.ACNO !== "") {
        // --- 處理專案回傳 ---
        prow.projectno = row.ACNO;
        prow.projectname = row.ACNAME;

        // 手動更新畫面的 Input
        $('#projectno' + targetIndex).val(row.ACNO);
        $('#projectname' + targetIndex).val(row.ACNAME);
        
        isUpdated = true;
    }

    if (isUpdated) {
        // 標記修改狀態
        if (prow.MSTATUS !== "N") prow.MSTATUS = "U";

        $('#PickMin').bootstrapTable('updateRow', {
            index: targetIndex,
            row: prow,
            replace: true,
            reinit: false // 防止重新渲染導致焦點遺失
        });

        $('#exampleModal').modal('hide');

        // 🌟 額外加分：選完後自動 Focus 下一個欄位
        setTimeout(function() {
            if (windowType === "") {
                $('#projectno' + targetIndex).focus().select();
            } else {
                $('#Remark' + targetIndex).focus().select();
            }
        }, 300);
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
		{field:'SORTNO', title:'序號', align:'left', width:20, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 220px;' class='lotno-input' id='" + index + "SORTNO' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"SORTNO\",\"PickDetail\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{field:'ACNO', title:'會科', align:'left', width:20, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 220px;' class='lotno-input' onkeydown='AcnoEnter(event, this,"+index+")' id='" + index + "ACNO' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"ACNO\",\"PickDetail\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
        {field:'ACNAME', title:'會科名稱', align:'left', width:20, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 220px;' class='lotno-input' id='" + index + "ACNAME' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"ACNAME\",\"PickDetail\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }
		},
		{field:'OSEQNO', title:'KeyID', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
		{field:'STATUS', title:'狀態', align:'left', width:10, widthUnit:'%', visible:true, sortable:true,
		formatter: function (value, row, index) {
                    return "<input style='width: 60px;' class='lotno-input' id='" + index + "STATUS' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"STATUS\",\"PickDetail\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }
		},
    ],
    classes:'table',
    url: "/AC/A0004/PickDetail/",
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
        $('#ORDERnum').val('')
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



