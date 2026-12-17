'''
This is the coding question I had during my ansys screening interview
'''

class TokenItem:
    def __init__(self, tokenId, tokenName):
        self.tokenId = tokenId
        self.tokenName = tokenName
        self.children = []

    def AddChild(self, child): # child is a TokenItem
        self.children.append(child)
    def GetChildren(self): # returns a list of TokenItem objects
        return self.children
    def __repr__(self):
        return "TokenItem(tokenId={}, tokenName={})".format(self.tokenId, self.tokenName)

    # Task: import CreateTokenItemTree function

    def CreateTokenItemTree(listOfStrings): # e.g., ["soil-type", "tree-root-type", "tree-truck-color"]:
        """
        The function CreateTokenItemTree() should take a list of strings and create a  tree of token items 
        based on the tokens in each string. Each string represents a path through the tree, where there is 
        a token seperated by a hyphen
        """
        rootItem = TokenItem(-1, "")

        for path in listOfStrings:
            tokens = path.lower().split("-")
            cur = rootItem

            for token in tokens:
                newS = ''
                for c in token:
                    if c.isdigit():   
                        continue
                    else:
                        newS += c

                exisiting_child = None
                for child in cur.GetChildren():
                    if child.tokenName == newS:
                        exisiting_child = child
                        break
            
            if exisiting_child:
                cur = exisiting_child
            else:
                new_item = TokenItem(-1, token)
                cur.AddChild(new_item)
                cur = new_item
        
        return rootItem

        