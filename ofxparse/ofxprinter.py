import six


class OfxPrinter():
    ofx = None
    out_filename = None
    out_handle = None
    term = "\r\n"

    def __init__(self, ofx, filename, term="\r\n"):
        self.ofx = ofx
        self.out_filename = filename
        self.term = term

    def writeLine(self, data, tabs=0, term=None):
        pass

    def writeHeaders(self):
        pass

    def writeSignOn(self, tabs=0):
        # signon already has newlines and tabs in it
        # TODO: reimplement signon printing with tabs
        pass

    def printDate(self, dt, msec_digs=3):
        pass

    def writeTrn(self, trn, tabs=5):
        pass

    def writeLedgerBal(self, statement, tabs=4):
        pass

    def writeAvailBal(self, statement, tabs=4):
        pass

    def writeStmTrs(self, tabs=3):
        pass

    def writeBankMsgsRsv1(self, tabs=1):
        pass

    def writeOfx(self, tabs=0):
        pass

    def writeToFile(self, fileObject, tabs=0):
        pass

    def write(self, filename=None, tabs=0):
        pass
