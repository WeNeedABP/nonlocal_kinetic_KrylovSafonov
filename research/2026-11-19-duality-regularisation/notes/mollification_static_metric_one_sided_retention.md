# Static full-phase envelopes: linear-height retention and a finite full-horizon proposal budget

Date: 19 November 2026 UTC. Author: `/root/kinetic_mollification`.
Version 2; version 1 is preserved at `../versions/mollification_static_metric_one_sided_retention_v1.md`, blob `f1b287344e4ee2492c9311ccc1ed91235cc2dedc`.
Status: new specialization and explicit conditional native gate;
independent audit requested. A singular focusing metric is unnecessary
when two envelope low sets are separated already at a fixed precision.
This removes the metric reaction and the small positive power from that
version of the gate. The remaining numerical comparison is not claimed
to hold.

Complete inputs read: the global bounded-height guard at
`8640beed086a04e7a13c4191372426f749e8aa2b`, independently audited at
`f1e25fa750647684ec760a00c74062c2bfa4cf96`; the one-sided selector
`root_one_sided_semiconcave_selector.md`,
`dc05113153b9880f6b186273d927c896046d660e` (OS); the native receiving
geometry and true-stop proof in C, `24a8a7425d007f8800d4ca643237b09bca4a0370`,
reviewed independently at `8322ba0785cc525f583e853b745cb3ec2fdee62f` and
`234a322b1ad2d390fa9a1df63ede8ea8aee2d1c7`. The complete same-row nonsmooth source companion
`duality_same_row_semiconcave_source_passage.md`, blob
`1a8d2f565af07108adc231acdea6e15f523a0f61`, and its matching audit
`e7e33c614041335970267ab7a6c159581aebb565` were also read. Its law is
selected once, not from new mollified fields. The complete sublinear
source note `root_one_sided_sublinear_source_budget.md`, blob
`95bb324da3eef74d28c36e868023ae8310b75be7`, supplies the stopped Bihari
argument repeated below at beta=1. The upper-core sign antecedent is
FEC `6fac4ef5a9bf5f7a6c23a9ad64a9170fc5d39138`, read in full; this note
does not claim that sign choice as new.

## 1. Constant metric in the moving forecast chart

Fix a physical horizon T>0 and c(t)=T-t. Let H be a fixed positive
definite phase matrix, independent of t. Let g_i be the two globally
nonnegative native receiving fields with the fixed bounded height guard
from G. Their own births are zero and every active source contact in
the cap below is inside a fixed original classical compact. Define

    U_i(t,Y,V)=inf_(A,v)[g_i(t,A-cv,v)+xi^T H xi],
    xi=(Y-A,V-v),
    U=min(U_0,U_1).                                  (B1)

The physical law has `Y=X+cV`, hence no deterministic Y drift, and
its actual jumps are `J_cw=(cw,w)`. At a differentiability contact,

    partial_t U=T g_i,                              (B2)

because c'=-1 and H'=0. There is NO metric derivative source. The
contact penalty is invariant when both output and competitor are
shifted by J_cw. Thus all full receiving gaps are nonnegative exactly
as in G/C.

Suppose the full original source at these contacts is at most S,
where S>=1 includes the guard charge and the honest fixed-classical
residual. Take M>ST and apply the concave LINEAR cap

    F(t,z)=min(U(t,z)+S(T-t),M).                     (B3)

No positive power beta is needed: there is no metric charge requiring
concavity payment and no stable-copy moment restriction. Let
`K_*=sup_(0<=t<=T) ||J_c^T H J_c||`. The global bounds are

    Sc<=F<=M,             (t<T),
    (delta_(J_cw)^2 F)_+<=2K_*|w|^2.               (B4)

The same capped semiconcavity/BV argument, with the guard already
making all active contacts source-valid, gives

    partial_t F+P^-F+R<=0.                          (B5)

All original receivers are kept before the cap is applied to U. At a
plateau sender every outgoing F increment is nonpositive. The downward
corner of the cap adds no adverse distributional measure.

For example take `ell=lambda/2`, `u=Lambda+lambda/2`. The scalar contact
comparison from G8 and the full cap remainder show that the reserve can
be chosen with

    R >= (lambda/4)int|delta_(J_cw)^2 F|nu(dw),       (B6)

and, at every strict nonflat sender, in addition with the original
receiving-gap reserve

    R_gap >=lambda int G_w nu(dw),
    G_w=g_i(x*,v*+w)+P_pre-U(z+J_cw)>=0.            (B7)

Indeed the untransformed costs are `(lambda/4)int|delta^2 U|`
and `lambda int G_w`; the full concave-cap remainder is at least
`(lambda/2)G_phi`. Since
`int|delta^2 F|<=phi'int|delta^2 U|+2G_phi`, (B6) follows while B7
is retained separately. Reducing either constant is harmless if an
additional portion is reserved for another use.

## 2. The upper-baseline law has finitely many proposals through T

Fix a CONSTANT e>0 and use OS's one-sided selector on F:

    q=u-(u-ell)D_+/sqrt(D_+^2+e^2F^2),
    D=delta_(J_cw)^2 F.                             (B8)

At t=T the value may be assigned arbitrarily within the same even
stable interval; that single time has zero compensator measure. Its
source is

    partial_t F+L_q F+R<=a_e(t)F,
    a_e(t)<=C e^(1-sigma/2)(K_*/(S c))^(sigma/2).    (B9)

The sharper local-height form, without replacing F by its floor in
the source, is

    partial_t F+L_q F+R<=b F^(1-r),
    r=sigma/2 in (0,1),
    b=C K_*^(sigma/2)e^(1-sigma/2).                (B9a)

At a nonplateau sender this is OS U4 with K_F=K_* and F=U+Sc.
On the plateau the selector error vanishes because D<=0. Thus B9a
is valid globally and retains the same R as B9.

The deterministic proposal envelope is

    rho_t(w)=(u-ell)min(1,2K_*|w|^2/(eSc)).          (B10)

Because sigma<2, BOTH complete horizon integrals are finite:

    A_e:=int_0^T a_e(t)dt
      <=C (K_*/S)^(sigma/2)e^(1-sigma/2)T^(1-sigma/2),
    A_prop:=int_0^T int rho_t nu dt
      <=C (K_*/S)^(sigma/2)e^(-sigma/2)T^(1-sigma/2). (B11)

The factor `1/(1-sigma/2)` is included in C. There is no negative
power of an independent observation width, no Jensen source, and no
metric reaction a_0.

Set `k_*=u-rho_t`, an additive deterministic even row in [ell,u], and
interlace its process with independent proposals of intensity rho_t nu.
The total proposal count on the ENTIRE [0,T] is almost surely finite,
even though its instantaneous intensity can diverge as t tends to T.
Accept with probability `(q-k_*)/rho_t`. This constructs one actual
consistent Markov family for the common union row, without needing
spatial regularity of the Borel selector. The original kinetic relation
and the complete stable small-jump component remain exact.

The upper likelihood bound is `dQ/dP^u<=exp(A_prop)` through T. The
no-proposal event is independent of the additive k_* path and has
probability exp(-A_prop). If beta_0(T) is the common-component mass
of the two constant-ell kinetic endpoint laws from the original
entrances, the two actual endpoint laws therefore have common mass

    omega>=exp(-A_prop) beta_0(T).                  (B12)

The exact terminal density comparison is also legitimate here; unlike
the singular focusing construction, all proposals are integrable up
to that endpoint. This fact is specific to B8, not a claim for arbitrary
measurable stable rows.

## 3. Fixed precision suffices for low-colour separation

Let h>0 be the retained native height and choose M>h+ST. At any
output with U_i<=h every contact has field height and penalty at most
h. Choose the fixed H so that two such contacts at one output, or a
literal shifted pre-contact and a post-contact at a jump output, have
original same-time kinetic distance at most exp(-L).

For an explicit sufficient choice, use

    H=Q diag(I,(1+T^2)I).

Two contacts with penalty at most h then satisfy
`|Delta v|+|Delta x|<=C sqrt(h/Q)` throughout [0,T]. For h/Q<=1 their
native d0 distance is at most `C(h/Q)^(1/[2(1+sigma)])`. Hence a fixed

    Q>=C h exp(2(1+sigma)L)                         (B13)

suffices, with all geometric constants included. Its jump coefficient
has `K_*<=Q(1+2T^2)`.

The exact native sum/individual-difference inequalities from C then
give the same lower receiving margin

    gamma_(alpha,j)=
       [2exp(-c_delta alpha)-1-exp(-alpha L)-2delta_j]/alpha
                                      -2h-C_B exp(-L).

The fixed bounded guard only increases the sum and adds its explicit
Lipschitz constant to C_B. Choose L so that

    gamma_*:=L-2c_delta-2h-C_B exp(-L)>0.            (B14)

After fixing all these parameters, take the prescribed j-first limit
at each sufficiently small alpha. Then gamma_(alpha,j)>=gamma_*/2;
write gamma for that uniform positive margin. Opposite low envelope
colours cannot coexist at the SAME output. For a low-to-low colour
flip at a jump, the original receiving gap satisfies

    G_w>=gamma+P_pre+P_post>=gamma.                 (B15)

This is C's exact full receiver calculation with no auxiliary copy.
It does not require terminal contacts to equal the terminal original
phase. At time T the TWO ENVELOPE low sets `{U_i(T,.)<h}` are already
disjoint by B14. That is the only terminal separation needed here.

## 4. Linear source retention and the remaining explicit gate

Apply the legitimate same-row stopped source inequality to B9.
At either own birth, F(0)=ST exactly. At every bounded honest stop,

    E[e^(-A_e(theta))F(theta,Z_theta)]
       +E int_0^theta e^(-A_e(t))R(t,Z_t)dt <=ST.    (B16)

There is also a sharper, nondiscounted bound retaining the WHOLE reserve.
Let `n(t)=E F_(t wedge theta)+E int_0^(t wedge theta) R ds`. B9a and
concavity of x^(1-r) give

    n(t)<=ST+b int_0^t n(s)^(1-r)ds.

Apply the elementary Bihari calculation to the absolutely continuous
right side, or to a positive approximation at a zero birth. It yields

    E F_(t wedge theta)+E int_0^(t wedge theta) R ds
      <=[(ST)^r+r b t]^(1/r).

In particular define the fully explicit best available debit

    B_* = min{ exp(A_e)ST,
       [(ST)^(sigma/2)+C K_*^(sigma/2)
                      e^(1-sigma/2)T]^(2/sigma) }.   (B16a)

Every stopped value and the whole reserve are bounded by B_*.
The nonnegative reserve is included before applying Bihari, so it
is not accidentally omitted from the bound. All stopping is on
the original actual law; the active-set expectation is at most
the corresponding stopped expectation.

Use the first exit of U from its strict h strip. Its postjump value is
literal and F at the exit is at least h, since M>h. Hence

    P(high-height exit)<=B_*/h.              (B17)

On the retained low strip continuous colour changes are excluded by
B14. Each actual low-to-low jump flip pays B15 in the original reserve.
The actual row is at most u, so the full predictable compensator and
B7 give

    P(any low-to-low flip)
       <=E[number of flips]
       <=[u/(lambda gamma)]B_*.              (B18)

At a fixed original classical stage all fields are continuous; a
sequence of low colour switches accumulating at a finite time would
produce a forbidden low tie by cadlag continuity. Thus B17--B18 cover
all ways the immutable own birth colour can cease to be read at a
terminal low output. There is no source-region exit because of the
global guard.

Since the two terminal envelope low sets are disjoint, their common
actual terminal measure from B12 yields a contradiction whenever

    2 B_* [1/h+u/(lambda gamma)]
                 < exp(-A_prop) beta_0(T).         (B19)

This is a stronger and simpler sufficient gate than the earlier
power/copy/focusing certificate: its leading source is LINEAR in T with the stronger Bihari
certificate B16a, its metric
is fixed, and its entire proposal budget is finite. It remains a
CONDITIONAL gate. The precision Q in B13 grows exponentially in the
native separation level, while B11 and beta_0(T) must be evaluated at
that same choice. In particular, merely taking T to zero at fixed
h,Q does not certify B19 from a reference lower bound of order T^P
with P>1: the displayed loss is of order T. No such limit is declared
a contradiction or a counterexample to the theorem.

The next executable question is a source-sensitive comparison on the
actual communicating cohort, or a sharper relation between precision,
receiving margin and common mass which makes B19 strict. The static
specialization removes unnecessary singular focusing costs without
pretending that this last inequality has been proved.
