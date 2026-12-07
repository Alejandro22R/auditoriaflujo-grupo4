from agent.bank import build, CLRS
from algorithms.maxflow import edmonds_karp, min_cut
from validators.report import make_report


def clrs_report():
    net = build(6, CLRS)
    result = edmonds_karp(net, 0, 5)
    return make_report(net, 0, 5, result, min_cut(net, 0))
