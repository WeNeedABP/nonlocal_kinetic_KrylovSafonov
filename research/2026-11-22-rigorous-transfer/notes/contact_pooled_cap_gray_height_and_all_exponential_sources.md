# The pooled gray height pays both caps and every exponential source

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **PGC35**. Status: proved corollary of the actual DCC law;
independent audit requested. No Euler-weighted sink or communication
estimate is inferred from the unweighted ledgers below.

## 1. Exact law, caps, and the inactive-source improvement

Use DCC35, `communication_direct_capped_common_calendar_law.md`, exact
`5cf0aecc91c7266e5a5dd228a410b92bfa9ee9b6`, and its audit
`../audits/contact_audit_direct_capped_common_calendar_law.md`, exact
`971f57c4998fad5e06cdca9f182b39d5b36fb543`.

There is ONE conservative calendar Markov law with generator

    A=Y+L_q,   Y=partial_t+v.grad_x,
    a<=q(t,z,w)=q(t,z,-w)<=b,

where the source-dependent excess over the full constant a-stable row
is confined to a finite annulus at the fixed classical stage. Its two
global cap fields satisfy 0<=f_i<=H, and at EVERY phase at least one
equals its global maximum H. Set

    J_i=(1/2)int |delta_w^2 f_i|nu(dw),
    A f_i+delta J_i<=C,   0<delta<=a,   C>=0.         (P1)

All sources and every receiving value are those of these actual caps.
For an inactive field f_i=H, at interior calendar times Yf_i=0,
P_i=0, and in fact

                    A f_i+delta J_i<=0.             (P2)

This survives optional source smoothing: every row in [a,b] has the
same sign at a global maximum. At an initial boundary a one-sided
negative derivative only improves P2. Single terminal times do not
enter the occupation integrals.

The starting law may be the pooled two-anchor mixture. Write

    D=f_0+f_1-H=min(f_0,f_1)>=0,
    d_0=E D(0,Z_0).                                 (P3)

At native own-anchor starts d_0=o_j(1), even though the other individual
cap initially equals H. This is the key distinction from applying an
individual-height ledger to the wrong color.

## 2. Both unscaled cap resources on the entire pooled law

At every source, P1 is needed for at most one field and P2 for the
other. Hence

    A D+delta(J_0+J_1)<=C,
    (A f_0)_++(A f_1)_+<=C.                         (P4)

For every bounded actual stop tau<=T, full-tail Dynkin gives

    E D(tau,Z_tau)+delta E int_0^tau(J_0+J_1)dt
                                      <=d_0+C E tau.             (P5)

The true global cap values are kept at every jump receiver. There is
no height killing or phase exit in the law.

The pointwise identity

    |A f_0|+|A f_1|
       =2[(A f_0)_++(A f_1)_+]-A D
       <=2C-A D

and signed Dynkin yield

    E int_0^tau(|A f_0|+|A f_1|)dt<=d_0+2C E tau.    (P6)

Since |L_q f_i|<=b J_i, P5--6 give

    E int_0^tau sum_i[J_i+|Yf_i|]dt
                              <=C_(a,b,delta)[d_0+C E tau].       (P7)

Thus BOTH original cap curvatures and material actions are paid on the
whole pooled base. The bound is independent of H. It is stronger than
an own-color-only application of DCC's individual initial-height term.

Also, for 0<L<H, the actual first-crossing argument gives

    P(sup_{t<=T}D(t,Z_t)>=L)<=(d_0+CT)/L.           (P8)

This maximal statement includes every true jump receiver and leaves
the conservative law running after the proof stop.

## 3. A single gray potential pays both exponential convex remainders

Fix ANY beta>0, independently of H, and put

    g_i=exp(-beta f_i),  ell=exp(-beta H),
    E_beta=1+ell-g_0-g_1=1-exp(-beta D)>=0.          (P9)

The equality uses the exact maximum-cap property, not an approximation.
Its initial expectation is at most beta d_0.
Let

    B_i=int[g_i'-g_i+beta g_i(f_i'-f_i)]q nu>=0.    (P10)

The exact chain formula is A g_i=-beta g_i A f_i+B_i. Weight P1
by g_i for the possible active field and P2 by g_i for the inactive
one. If both are inactive the same upper bound remains valid. This
gives

    sum_i g_i A f_i
       <=C exp(-beta D)-delta sum_i g_i J_i.

Consequently the complete pointwise gray inequality is

    A E_beta+sum_i B_i+beta delta sum_i g_i J_i
                           <=beta C(1-E_beta).      (P11)

In particular, at every bounded actual stop,

    E E_beta(tau,Z_tau)
      +E int_0^tau[ B_0+B_1+beta delta(g_0J_0+g_1J_1)]dt
                         <=E E_beta(0,Z_0)+beta C E tau
                         <=beta[d_0+C E tau].        (P12)

This pays BOTH full exponential sources on the pooled base for every
fixed beta, without an exp(beta H) factor and without an H-sized
wrong-color entrance. A deterministic-time integrating factor also
gives

    E exp(-beta D(t,Z_t))
                     >=exp(-beta C t) E exp(-beta D(0,Z_0)),       (P13)

with the nonnegative birth/curvature terms retained if desired. P13
is an ordinary scalar consequence of P11; it does not identify either
weighted population with a new uniformly elliptic Markov law.

## 4. Full paired, material, and squared-jump feature resources

The elementary convex exponential inequality implies

    Gamma_q(g_i)<=4 B_i.

Writing the unit-row paired chain remainder gives pointwise

    J_(g_i)<=beta J_i+B_i/a,
    |Yg_i|<=beta |Yf_i|,
    |A g_i|<=beta |A f_i|+B_i.                     (P14)

Therefore P5--7 and P12 imply, for the same actual stop,

    E int_0^tau sum_i[Gamma_q(g_i)+J_(g_i)
                              +|Yg_i|+|A g_i|]dt
                     <=C_(a,b,delta) beta[d_0+C E tau].           (P15)

Every mark is present. A comparison row bounded above by Lambda is
dominated by (Lambda/a)q on nonnegative receiving integrands, so the
corresponding full squared-jump comparison energies are paid as well.
No such domination is applied to a signed material or collision term.

For beta=alpha/2 these are O(alpha) pooled resources in the native
order. For fixed beta they are structural O(beta) resources for the
more rapidly decaying exponential fields. The latter statement is
not an exponential moment bound on f_i: it concerns bounded decreasing
features and their actual convex chain sources.

## 5. What this changes, and what it leaves open

PGC uses the exact globally disjoint cap activity in a way absent from
a generic pair of nonnegative heights. It removes the individual
H-sized initial term by using D=min(f_0,f_1), and keeps both fields'
unscaled resources on the same conservative calendar base.

The positive birth terms in P12 may be useful in an Euler-weighted
entropy calculation. Their UNWEIGHTED integrals do not automatically
control the same terms multiplied by a singular Gaussian first
variation. Nor does P15 make the exponential Doob rows even or
uniformly bounded. Those receiving weights and the full horizontal
current remain actual obligations, as in EPC35 and EXR35.

All arguments are at a fixed classical stage with the exact DCC law.
The annulus and source smoothing may depend on that stage, while every
constant displayed in P5--15 is independent of those choices and of H.
No limiting source coefficient or law is substituted.
