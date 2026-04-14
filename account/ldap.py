from ldap3 import Server, Connection, ALL, SUBTREE, ServerPool,Reader

LDAP_SERVER_POOL = ["192.168.66.252:389"]
#LDAP_SERVER_PORT = 389
ADMIN_DN = "administrator@chiffon.local"
ADMIN_PASSWORD = "e04su3us;6n3c94dk4"


def ldap_auth(username, password, SEARCH_BASE):
    ldap_server_pool = ServerPool(LDAP_SERVER_POOL)
    conn = Connection(ldap_server_pool, user=ADMIN_DN, password=ADMIN_PASSWORD, check_names=True, lazy=False, raise_exceptions=False)
    conn.open()
    conn.bind()
    res = conn.search(
        search_base = SEARCH_BASE,
        search_filter = f'(&(objectCategory=Person)(sAMAccountName={username}))',
        search_scope = SUBTREE,
            attributes = ['cn', 'givenName', 'mail', 'sAMAccountName','sn','memberOf',],
        paged_size = 5
    )
    if res:
        entry = conn.response[0]
        if 'dn' in entry:
            dn = entry['dn']
            attr_dict = entry['attributes']
            attr_dict["status"] = False
            # check password by dn

            try:
                conn2 = Connection(ldap_server_pool, user=dn, password=password, check_names=True, lazy=False, raise_exceptions=False)
                conn2.bind()
                if conn2.result["description"] == "success":
                    attr_dict["status"] = True
                    attr_dict["password"] = password
                    return attr_dict
                else:
                    #print("auth fail1")
                    return attr_dict
            except Exception as e:
                #print("auth fail2")
                return attr_dict
        else:
            return {'status': False}
    else:
        return {'status': False}


def login(username,userpassword):
    SEARCH_BASE = {
        'KFI': 'ou=KFI,dc=chiffon,dc=local',
        'VPN': 'ou=VPN,dc=chiffon,dc=local',
        'ALL': 'dc=chiffon,dc=local',
    }
    for key,value in SEARCH_BASE.items():
        user = ldap_auth(username, userpassword, value)
        if user["status"] == True:
            user['key'] = key
            return user

    return {'status': False}


if __name__ == "__main__":
    print(login("", ""))
