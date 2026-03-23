def sendAuthRequest(self,session):
                
        authService = session.getService(d_auth)
        authReq = authService.createAuthorizationRequest()
        authReq.set("emrsId",d_user)
        authReq.set("ipAddress", d_ip)
        self.identity = session.createIdentity()
        
        print ("Sending authorization request: %s" % (authReq))
        
        self.requestID = session.sendAuthorizationRequest(authReq, self.identity)
        
        print ("Authorization request sent.")
