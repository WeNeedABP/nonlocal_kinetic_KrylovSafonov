# Actual kinetic terminal laws avoid one-sided monotone phase relations

Date: 2026-10-28. Author: /root/counterexample_probe. Status: complete
auxiliary corollary; fresh audit requested. Inputs: MGE1--5 in
`label_rigidity_monotone_graph_exclusion.md` and the construction MEX1
in `counterexample_probe_monotone_extension.md`.

## MRE1. Statement

Let (X,V) be an actual conservative kinetic law satisfying MGE1, in any
dimension and with any 0<sigma<2. Let E be a Borel subset of phase space
R^d_x x R^d_v. Suppose, for every (x,v),(y,w) in E, one of

    (v-w).(x-y)>=-L|x-y|^2,
    (v-w).(x-y)<= L|x-y|^2                              (MRE1.1)

holds, with a finite L>=0. At every deterministic t>0,

    P((X_t,V_t) in E)=0.                                (MRE1.2)

The conclusion also holds for countable unions of such sets, with
different signs and constants on different pieces. No single-valued
fiber or spatial-domain assumption is imposed. The frozen-time
statement integrates to zero occupation for an original jointly Borel
family of such sets; no jointly measurable extension is required.

## MRE2. Full-domain containing relation

Truncate E to E_B=E intersect {|x|<=B,|v|<=B}. For the lower sign,
the transformed set

    G0={(x,v+Lx):(x,v) in E_B}

is monotone, with bounded x and bounded second coordinate. The proof
of MEX1 through its minimum-norm Borel selector applies verbatim to
this RELATION: none of the outer-identity, Zorn, Farkas, compact-guard,
closed-fiber, or selector steps requires the input to be single-valued.
Only the final overwrite in MEX1 used a single-valued input, and that
step is unnecessary here. We obtain a closed maximal monotone relation
G containing G0, with full domain, compact convex fibers, and a finite
Borel selector A(x) in G_x.

Define

    H={(x,v):(x,v+Lx) in G},      b0(x)=A(x)-Lx.

The set H is closed, contains E_B, and satisfies the lower inequality
in (MRE1.1) between ANY two of its pairs. Its selector (x,b0(x)) lies
in H for every x. This selector need not recover all original fiber
values; only containment and pairwise monotonicity are used.

## MRE3. The MGE escape proof works for the containing relation

At s=t-delta freeze x0=X_s+delta V_s and use comparison velocity
b0(x0). With e aligned with V_s-b0(x0), the MGE2 event has a uniform
positive conditional probability and satisfies

    (V_t-b0(x0)).(X_t-x0)<=-(1/2)delta A_scale^2,
    |X_t-x0|<=(13/16)delta A_scale,

where A_scale=M delta^(1/sigma). If (X_t,V_t) belongs to H, its
comparison with (x0,b0(x0)) in H gives instead the lower bound
-L(13/16)^2 delta^2 A_scale^2. Thus the same contradiction and the
same uniform conditional escape gap hold for the CLOSED event
{(X_t,V_t) in H}. It is F_(t-) measurable because there is no jump
at a deterministic time. The MGE upward-conditional-expectation
argument gives P((X_t,V_t) in H)=0, hence zero probability on E_B.
Countable union over B proves (MRE1.2).

For the upper sign use G0={(x,-v+Lx):(x,v) in E_B}, and the selector
b0(x)=Lx-A(x). The resulting containing relation satisfies the upper
one-sided inequality. The MGE5 positive-position skeleton gives the
same contradiction. This proves both signs.

## MRE4. Limits

This includes multi-valued monotone relations such as convex
subdifferential graphs; no convex-analytic representation is needed.
For example a fixed position fiber {x0} x R^d is a monotone relation,
so the result also implies absence of point atoms in X_t.

It does not show that an arbitrary singular occupation carrier admits
a countable cover by these relations. The free-transport COG example
already blocks such a deduction from the positive-semidefinite moment
potential alone. Nor does this corollary preserve an arbitrary fixed
projection in the velocity component: a constraint on P V_t with
unconstrained complementary velocity is not generally a monotone
subset of the FULL phase space.
