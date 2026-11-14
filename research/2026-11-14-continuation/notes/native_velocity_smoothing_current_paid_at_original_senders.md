# Native velocity smoothing currents are paid at original senders

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **VSC**, version 1.
Status: written positive auxiliary estimate; independent audit requested.
The full kinetic reference-future comparison still requires spatial work.

This note gives a uniform-scale, SAME-field estimate that does not replace
original occupation by a reference receiver occupation. It uses the full
NGB centered curvature D_g and includes all receiving tails. For sigma=1
the smoothing kernel is exactly the velocity marginal of MSO's reference
Cauchy process; for general sigma the explicit Student kernel below is
used, with no unproved stable-density derivative estimate.

## 1. Frozen row and explicit smoothing kernel

Fix d>=1, 0<sigma<2, nu(dw)=|w|^(-d-sigma)dw, and one frozen
increment-even coefficient 0<=q_v(w)<=Lambda. The subscript v reminds
us that this is the actual original row at its parent. No derivative
of that row is used or assumed. Let

    r_l(y)=c_(d,sigma) l^sigma
                          (l^2+|y|^2)^(-(d+sigma)/2),
    P_l phi(v)=int r_l(y)phi(v+y)dy,       l>0.             (VSC1)

r_l is a positive, even probability density. Write

    H_(l,v)(y)=L_(q_v) r_l(y)
          =(1/2)int q_v(w)delta_w^2 r_l(y)nu(dw).           (VSC2)

The q_v in VSC2 is frozen throughout this convolution. It is not
silently changed to q_(v+y).

## 2. A scale-uniform generator kernel bound

There is a structural constant C such that

    |H_(l,v)(y)|<=C(l+|y|)^(-d-sigma)
                       <=C |y|^(-d-sigma),    y!=0.       (VSC3)

Also H_(l,v) is even, integrable, and int H_(l,v)=0.

Here is a direct proof. The explicit kernel satisfies

    ||r_l||_infty<=C l^(-d),
    ||D^2 r_l||_infty<=C l^(-d-2),
    |D^2 r_l(y)|<=C l^sigma |y|^(-d-sigma-2)
                                                  (|y|>=l).

When |y|<=2l, split physical marks at |w|=l. The paired small
integral is at most
C l^(-d-2) int_(|w|<=l)|w|^2nu(dw)<=C l^(-d-sigma).
The complementary integral is bounded by
C l^(-d) int_(|w|>l)nu(dw)<=C l^(-d-sigma).

When |y|>2l, split at |w|=|y|/2. On the inner part, Taylor's formula
and the far Hessian bound give

    C l^sigma |y|^(-d-sigma-2)|y|^(2-sigma)
       =C l^sigma |y|^(-d-2sigma)
       <=C |y|^(-d-sigma).

For the outer part the incoming terms are bounded by
C |y|^(-d-sigma) int r_l=C |y|^(-d-sigma), and the outgoing term
is at most C l^sigma |y|^(-d-2sigma). This proves VSC3.

Evenness follows from evenness of q_v and r_l. To justify zero mass,
first use a positive symmetric mark cutoff; every translated kernel
has mass one. The L1 paired-small estimate
||delta_w^2 r_l||_1<=C_l |w|^2 and the full large-mark estimate
justify Fubini and removal of that cutoff. VSC3 also directly gives
||H_(l,v)||_1<=C l^(-sigma), finite at each positive l.

The bound by nu in VSC3 is UNIFORM in l even though this last L1
norm is not. It is the native centered curvature that absorbs the
near-origin singularity in the application below.

## 3. Exact centered SAME-field current identity

Let g be the native positive Student ground, and let F be bounded.
Define the exact NGB centered increment

    D_g F(v,y)=[g(v+y)(F(v+y)-F(v))
                    +g(v-y)(F(v-y)-F(v))]/g(v),
    A_g F(v)=int |D_g F(v,y)|nu(dy).                       (VSC4)

Whenever A_g F(v)<infinity, the frozen-row smoothing current satisfies

    C_l^q F(v)
      :=[L_q P_l(gF)(v)-F(v)L_q P_l g(v)]/g(v)
       =(1/2)int H_(l,v)(y)D_g F(v,y)dy,                 (VSC5)

and hence

    |C_l^q F(v)|<=C A_g F(v),                             (VSC6)

uniformly over every l>0 and every admissible frozen row.

To check the identity, convolution gives
L_q P_l(gF)(v)=int H_(l,v)(y)g(v+y)F(v+y)dy. This is legitimate
at each positive l: gF is bounded, r_l has integrable second
derivatives, and H_(l,v) is integrable. Subtract the same expression
with F(v) in place of F(v+y), and pair y and -y using evenness of H.
VSC3 and VSC4 then justify the final absolutely convergent integral.
No differentiability of F or classical equation for its NGB limit
is needed in this calculation.

When l is selected as a parameter depending on time or on a snapshot,
it is HELD FIXED inside both velocity generators in VSC5. VSC5 is
not a formula for L_q applied to v->P_(l(v))(gF)(v) with a varying
state-dependent scale.

## 4. True smoothed receiving fidelity

Since r_l(y)<=C l^sigma nu(y), the same even-pair identity gives

    |P_l(gF)(v)-F(v)P_l g(v)|
        <=C l^sigma g(v) A_g F(v).                        (VSC7)

For a fixed L<infinity and 0<l<=L, elementary Student convolution
estimates give

    P_l g(v)<=C_L g(v).                                   (VSC8)

For example, for large |v| split |y|<=|v|/2, where
g(v+y)<=C g(v), from the complement, where
r_l(y)<=C_L <v>^(-d-sigma) and int g<infinity. Bounded v follows
from boundedness and positivity of g on compact sets. The constants
may depend on the fixed ground normalization, not on l.

For a binary immutable i and 0<=F<=1, binary affinity is exact:

    P_l[g|F-i|](v)
      =P_l g(v)|F(v)-i|
           +(1-2i)[P_l(gF)(v)-F(v)P_l g(v)].              (VSC9)

Therefore

    P_l[g|F-i|](v)
       <=C_L g(v)|F(v)-i|
                          +C l^sigma g(v)A_g F(v).        (VSC10)

This is a TRUE full receiving loss. It is linear in the native value
and curvature errors. It does not require taking a square root of the
full jump energy or discarding an outer receiving tail.

A complementary square estimate follows directly from r_l<=C l^sigma nu:

    P_l[g(F-F(v))^2](v)
       <=(C l^sigma/lambda_0) g(v) Gamma_(qg'/g)F(v),      (VSC11)

when q>=lambda_0. VSC10 is stronger for the binary absolute error
when the full D_g work is available.

## 5. Actual native consequence

Use the SAME NGB Bellman limit F, the SAME original first-source
population M_t, the SAME g, and all actual physical tails/exits.
NGB20 and its native value estimate, after the exact bounded-potential
Student endpoint conversion, give on the fixed original strip BEFORE
the support of the actual future reward

    int E_(M_t) g(V)[|F(t,X,V)-I|+A_gF(t,X,V)]dt <=C d_j.  (VSC12)

The original birth may remain latent in the common-time mixture;
its fixed normalized mass and bounded Student potential only change
a structural constant. The conversion is the one already justified
in NLA/NGB, not an occupation comparison with a new continuation.

Apply VSC6 and VSC10 pointwise at the original sender (t,X,V), then
integrate on that actual population. For any deterministic positive
scale schedule l(t)<=L, with scale frozen inside the physical current,

    int E_(M_t) g(V)|C_(l(t))^q F(t,X,V)|dt <=C d_j,
    int E_(M_t) P_(l(t))[g|F(t,X,.)-I|](V)dt <=C_L d_j.    (VSC13)

The receiving phase has the SAME current time and spatial coordinate
as the sender. A genuine velocity reference copy has been averaged,
but no future kinetic path has been substituted for the original law.

At sigma=1, r_l is the isotropic Cauchy density (with the usual
dimension-dependent relation between l and generator time). Thus
VSC13 applies directly to the velocity marginal of MSO's constant
Cauchy reference future. At other sigma it is proved for the explicit
Student family VSC1. An exact stable-family extension would need its
corresponding displayed density/derivative bounds; it is not assumed
merely from the word stable.

## 6. Why this does not yet pay the full MSO future mismatch

VSC13 controls F(t,x,W) with a velocity receiver W. MSO's terminal
synthetic phase is (x+tau v+S_tau^x,W) at a later physical time.
Replacing the former field value by

    F(t+tau,x+tau v+S_tau^x,W)

requires actual kinetic transport/time work along a reference future.
That replacement is not present in VSC5--13.

At a fixed classical approximation F_n, the exact natural-reference
Dynkin formula displays the extra occupation. Let Q_s be the original
natural row q_s g'/g and Q_kappa the constant-kappa natural row.
Before the actual fixed future reward, F_n satisfies

    (T+L_(Q_s))F_n=-J_n.

Consequently along the reference natural continuation,

    E_(t,z)^(Q_kappa) F_n(u,Z_u)-F_n(t,z)
       =E_(t,z)^(Q_kappa) int_t^u
              [-J_n+L_((kappa-q_s)g'/g)F_n](r,Z_r)dr.     (VSC14)

At this fixed classical stage every term is well-defined. The full
coefficient-difference action can be bounded by a structural multiple
of the FULL A_g F_n, but NGB's uniform estimate for F_n directly pays
its controlled annulus, followed by the prescribed limit for F.
Neither full uniform passage on the hybrid law nor domination of its
occupation by the original M_r is supplied by VSC14.

The actual expectation obtained after averaging g-weighted original
senders is over the hybrid population

    [g(v)M_t(dx,dv,di)] P_(t,r)^(Q_kappa),

with the exact endpoint/Feynman--Kac conversion for MSO's original
reference law:

    E_(t,z)^(orig,kappa)[g(V_u)Phi(Z_u)]
       =g(v) E_(t,z)^(Q_kappa)
                  [exp(int_t^u V_g^kappa(r,Z_r)dr)Phi(Z_u)],
    V_g^kappa=L_kappa g/g,       |V_g^kappa|<=C.            (VSC15)

This bounded positive factor preserves nonnegative estimates up to
a structural constant; it does not replace the hybrid occupation.
Its nonnegative work cannot
be replaced by the already-paid original M_r work without a separate
argument. A constant-reference future is generally outside NGB's
small original-even control ball.

Thus VSC supplies a new positive original-sender estimate for an
actual part of the reference comparison. The remaining obligation
is the spatial/temporal reference continuation or a signed current
argument that avoids that occupation altogether. No target resolution
or closing reference-current bound is claimed.

Exact inherited sources:

- NGB v2, 2c07b3240b5265ba83bfe59e03f373e114d57ef8:
  D_g, uniform native full curvature of the limit, and SAME-field value work.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9:
  bounded-potential Student endpoint conversion and original first sources.
- MSO v1, c7ed0808b0f05f3187ccd2900dc006113aba70d4:
  coevolving terminal reference observation and its distinct kinetic future.

All new kernel bounds and current identities are proved explicitly above.
