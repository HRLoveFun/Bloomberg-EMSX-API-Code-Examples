AUTHORIZATION_SUCCESS           = blpapi.Name("AuthorizationSuccess")
AUTHORIZATION_FAILURE           = blpapi.Name("AuthorizationFailure")

... 

if msg.messageType() == AUTHORIZATION_SUCCESS:
                print("Authorization successful....")
                print ("SeatType: %s" % (self.identity.getSeatType()))
                self.sendDataRequest(session) # We can now use the identity to make service requests

            elif msg.messageType() == AUTHORIZATION_FAILURE:
                print("Authorization failed....")
                # insert code here to automatically retry authorization...
                
