# Balanced physical replacement with exact uniform-color deaths

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **BUD**, version 1.
Status: proved mass-conserving physical source/current construction,
conditional on CBR's audited observation/current inputs. Native fine
fidelity remains open. Independent audit requested.

Killing each selected parent is not the only way to compensate CBR's
balanced physical births. Uniform deaths within each color have an
exact, favorable risk cost after the two receiving-g color masses
are normalized equally. This yields a physical replacement ensemble
with constant receiving-g mass and a positive net birth-minus-death
Brier gain in the small-risk region. All death and bounded color
normalization currents are retained. No fine theorem for the new
population is inferred from its conserved mass.

## 1. Common starting population and exact color normalization

Use CBR v1, exact blob `814078e9ba9d8ed1943d40ed4591b8f03121b960`:
the original q continuation, g, centered Student reference C_tau,
mass m_tau in [m_-,m_+], output F=X+tau(V+Y), and its complete
physical current. Fix one physical time t_0 after the original first
birth strip and before the compact horizon interval J. Each original
color has a structural positive g-weighted mass there.

Rescale each color of that ONE original M_(t_0) by a structural
positive constant so that

    P_0(t_0)=P_1(t_0)=P/2,
    P_i(t)=int g(v)dM_i(t),                            (BUD1)

where P>0 is fixed, for example P=1. This preserves the original
linear native initial errors and the compact coarse overlap by
structural factors. The initial population can be common to all T;
the later feedback is still T-dependent and is not renamed a common
native prior across observation scales.

Let p_i(f), p(f), u(f), and R be the CURRENT total CBR outputs and
risk. Write

    r_0=u, r_1=1-u,
    R_i=int p_i(f)r_i(f)^2df,  R_0+R_1=R.              (BUD2)

The total output mass is m_tau P and hence R<=m_tau P/4.

## 2. Births, deaths, and bounded normalization are all explicit

Use exactly CBR15's physical births with rate beta>=0:

    B_i(dx,dW)=beta int M_i(dx,dv)
        [g(v)/g(W)] C_tau(W-v) r_i(x+tau W)dW.          (BUD3)

Their receiving-g mass is beta R PER COLOR. Introduce uniform
physical deaths within that color,

    D_i(t,dz)=delta_i(t)M_i(t,dz),
    delta_i=beta R/P_i.                               (BUD4)

These deaths do not redraw a reference variable and are not selected
using the dying particle's auxiliary output. Their observation loss
is exactly delta_i R_i.

The original q ground potential is still present. Define the bounded
scalar

    c_i(t)=[int (L_qg)(t,z)dM_i(t,z)]/P_i(t),
    |c_i|<=C_g.                                      (BUD5)

Evolve the physical population by

    partial_t M_i=A_q^* M_i+B_i-delta_i M_i-c_i M_i.   (BUD6)

If c_i<0 its last term is an explicitly retained uniform positive
birth; if c_i>0 it is an explicitly retained uniform death. It does
not change q between events. Taking the g integral in BUD6 gives

    P_i'=int L_qg dM_i+beta R-delta_i P_i-c_i P_i=0.   (BUD7)

Thus BUD1 holds at every later time. In particular delta_0=delta_1
=2beta R/P: the principal mass-compensating death is color blind
after this normalization. Only the bounded ground corrections c_i
can differ between colors.

On every fixed positive prefix beta is bounded in the applications
below. CBR's positive mild-source construction extends to these
bounded deaths and scalar corrections. The weighted masses stay
positive and fixed, so no division by a vanishing color mass occurs.
The source and scalar maps are locally Lipschitz in the same weighted
total-variation space used in CBR. The unweighted source bound in
CBR13 and Gronwall retain finite unweighted masses on each such prefix.
All receiving tails and actual q marks remain present.

## 3. Exact net source gain

CBR18--19 gives the SAME-posterior positive birth loss

    beta m_tau R/2<=S_add<=beta m_tau R.               (BUD8)

The uniform death loss is exactly

    S_die=sum_i delta_i R_i
           =beta R sum_i R_i/P_i
           =2beta R^2/P.                             (BUD9)

Combining these, with rho=4R/(m_tau P) in [0,1], proves

    S_add-S_die
          >=(beta m_tau R/2)(1-rho)>=0.              (BUD10)

In particular, on R<=m_tau P/8,

    S_add-S_die>=beta m_tau R/4.                      (BUD11)

This is a genuine positive replacement-current estimate. It is not
obtained by deleting death mass. A parent-tied death rate involving
an average of r_i would have a different product with the dying
particle's loss and does not satisfy BUD9 by substitution.

The bounded corrections c_i contribute exactly sum_i c_i R_i to
the REVERSE current, with absolute value at most C_g R. They therefore
belong to its harmless structural C R clock, rather than vanishing.

## 4. The complete current in the small-risk region

Let A_c=E_N[chi(Y)r_I(F)^2], where CBR's centered Student score is
chi(y)=m_k |y|^2/(1+|y|^2). Then 0<=A_c<=m_k R. CBR11, all the
death faces above, and the bounded normalization give

    R'_(tau)<=C R+R/(tau z)-c_L L_a/(tau z)
                 -c_sm D_sm-c_lg R_lg
                    +A_c/tau-(S_add-S_die).          (BUD12)

There is no original post-t_0 source on this strip; its original
coarse population is the actual initial face. Select

    beta=4m_k/(m_- tau).                              (BUD13)

Whenever R<=m_- P/8, BUD11 cancels the COMPLETE positive reaction
A_c/tau. Thus, in this region, the exact upper current is

    R'_(tau)<=C R+R/(tau z)-c_L L_a/(tau z)
                                      -c_sm D_sm-c_lg R_lg. (BUD14)

The physical core, all large receivers, and the moving lower age face
are the ones of the total population. No original-population negative
form is substituted for a new one.

The restriction to small risk does not obstruct a c/z LOWER barrier
for this new ensemble. The normalized original coarse population has
R(T,T-t_0)>=c_0>0 uniformly on the retained compact horizon interval:
the original compact colored masses and the positive reference kernel
give this directly. Let z_0(T)=log(tau_*/(T-t_0)). Choose c>0 small
enough that

    b_T(z)=c exp(C tau_*exp(-z))/z

lies below both its actual coarse risk and m_- P/16. Whenever the
actual risk is below m_- P/8, BUD14 is equivalent to

    d_z[z exp(-C tau(z))R(T,z)]>=0.

A first-crossing argument therefore prevents R from crossing below
b_T. Crossings into the small-risk region start at a strictly larger
threshold. The risk is absolutely continuous on each fixed prefix,
so this a.e. comparison is legitimate. Consequently

    R(T,z)>=c exp(C tau(z))/z                          (BUD15)

on every such prefix. This is an auxiliary lower bound for the NEW
mass-conserving population, not a contradiction with the original
native fine budget.

## 5. A generic balanced density multiplier

The algebra also applies if BUD3 has a common nonnegative multiplier
L(F) in addition to r_i(F). Put

    A_L=int a_post(f)L(f)df,
    a_post=p_0p_1/p.

Both raw focal birth colors then have density beta a_post L, and
their receiving-g mass is beta A_L per color. With uniform deaths
delta_i=beta A_L/P_i, the SAME current satisfies

    S_add-S_die
       >=(beta m_tau A_L/2)[1-4R/(m_tau P)].           (BUD16)

This formula retains the actual scalar A_L rather than replacing
it by R. If a separately proved reaction-weighted multiplier has
A_L=A_c, choosing beta>=4/(m_-tau) pays the reaction in the same
small-risk region. That multiplier's construction and any sharper
birth-mass bound remain assigned to the separate CBR extension.

## 6. What mass conservation does not pay

The new receiving-g total mass is exactly P, so CBR's mass blowup
has been removed. The source still changes phase populations in a
T-dependent way. In particular its native sharp-decoder fidelity,
the common-prior horizon layer cake, and the new-population moment
or displacement budget have not been established by BUD7.

For a bit-specific nonnegative native field H_i the exact source
and death pairing is

    sum_i int g(W)H_i(t,x,W)dB_i
                 -sum_i delta_i int g(V)H_i(t,X,V)dM_i.

The second term is favorable, but there is no established comparison
between its conditional H_i values and the first term's selected
receivers. One may not infer that this net error is nonpositive from
BUD10, which concerns the OBSERVATION posterior loss instead. PBF's
fine-potential and native classifier tradeoffs remain relevant.

Thus the next concrete native action is to bound this actual net
decoder/field error, or to prove a fine budget for BUD6 retaining
its uniform death and bounded normalization terms. Bounded mass,
positive net Brier gain, and a c/z current barrier alone do not
settle the authoritative target.

Exact inputs read: CBR `814078e9ba9d8ed1943d40ed4591b8f03121b960`;
PBF `c65ed5b181a2645abd1972f3d22c02e31f07d820`;
PBF-C `89f9964f93e90f45e6219c529d37be1b69c6d009`;
and the original ground/current identities bound by those notes.
The uniform-per-color death rule, its exact risk cost, and the
small-risk barrier were derived by /root/repo_setup after /root
requested a genuine mass-conserving replacement calculation.
