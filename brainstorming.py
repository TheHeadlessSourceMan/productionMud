import typing
from pynode import Node


class Noun(Node):
    pass


class Storage:
    """
    Place where nouns live

    (Acts as a FIFO)
    """
    def __init__(self):
        self.maxCapacity:typing.Optional[int]=None
        self.minCapacity:int=0
        self.canHoldTypes:typing.List[Noun]=[] # what types of nouns this can hold
        self._nouns=[]

    def __len__(self):
        """
        how many are currently stored

        NOTE:if minCapacity is set,you may not be
        able to actually get this many
        """
        return len(self._nouns)

    def __iter__(self):
        """
        iterate over the nouns without removing any from the list
        """

    def remove(self,howMany:int)->typing.Generator[Noun]:
        """
        Get however many items from the list

        Can raise exception if you cannot get enough
        items without exceeding minCapacity limits

        :param howMany:[description]
        :type howMany:int
        :return:[description]
        :rtype:typing.Generator[Noun]
        """
        for c in range(howMany):
            if len(self._nouns)<self.minCapacity:
                raise IndexError('Out of available items in list')
            yield self._nouns.pop()

    def add(self,items:typing.Optional[Noun,typing.Iterable[Noun]])->None:
        """
        Add one or more Nouns to the list

        can raise an exception if attempting to add
        a Noun that does not exist in canHoldTypes
        or if adding would exceed capacity limits

        :param typing:[description]
        :type typing:[type]
        :return:[description]
        :rtype:[type]
        """
        if isinstance(items,Noun):
            items=tuple(items)
        for item in items:
            if self.maxCapacity is not None and len(self._nouns)>=self.maxCapacity:
                raise IndexError("Adding this item would exceed capacity")
            self._nouns.append(item)

    def canAdd(self,items:typing.Optional[Noun,typing.Iterable[Noun]])->bool:
        """
        determine if the items can be added without problem

        :param items:[description]
        :type items:Noun
        :return:[description]
        :rtype:bool
        """
        if isinstance(items,Noun):
            items=tuple(items)
        for item in items:
            # TODO:check the item type!
        if self.maxCapacity is not None and len(self._nouns)+len(items)>self.maxCapacity:
            return False
        return True


class Verb(Noun):
    """
    Takes input(s) and generates output(s)

    AKA,a "Function"

    NOTE:that a verb is a noun,thus the output of a verb
    can be other verbs.  For instance verb learnToPaint() ouputs
    the ability to paint() which can then output paintings.
    """
    def __init__(self):
        self.inputs:typing.List[Noun]=[]
        self.outputs:typing.List[Noun]=[]
        self.rate:float # how long it takes to turn inputs into outputs

    def isStart(self):
        """
        "an object at rest will stay at rest unless outside force"
        -Newton (paraphrase)

        This is the outside force that makes the system start.
        """
        return not self.inputs

    def isEnd(self):
        """
        A verb with "no output" or whose output is beyond
        the system,for instance printData,displayData,or sellItem

        IMPORTANT:Try to avoid using these. With creative
        thinking,you can often make what you're doing into a
        regular verb with output.  For instance,the output
        of sellItem might be money,which can feed back around.
        """
        return not self.outputs

    def run(self,inputs:typing.List[Noun])->typing.List[Noun]:
        return


class Process(Noun,Verb):
    """
    A group of interlinked nouns and verbs.
    """
    def __init__(self):
        self.nodes:typing.List[Node]

class Model(Process):
    pass