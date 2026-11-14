# Centered reference noise and a balanced physical child source

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **CBR**, version 1.
Status: positive observation/current construction and exact balanced
physical source; independent audit requested. The augmented native fine
budget is open. No resolution of the target is claimed.

The terminal reference weight can be centered on the independent
increment Y, instead of the receiving velocity V+Y. This preserves the
complete physical-current payment and makes the reference experiment a
common additive channel after the physical focal coordinate X+tau V.
A correlated physical birth at W=V+Y then retains its balanced output
after a fresh reference sample. This repairs the particular independent-
resampling loss in BCP. The later native fine budget of these new physical
cohorts is a separate obligation and is retained below.

## 1. Centered reference measure and its native inputs

Let 0<sigma<2, g(v)=epsilon_0 r(v), r(v)=c<v>^(-d-sigma), and keep the
actual original-even row q and original first-product population M_t.
Choose the fixed centered weight

    k(y)=<y>^(-m_k),       m_k=2d+2sigma+2.                 (CBR1)

All constants may depend on this structural exponent. Put

    t=T-tau,  a=A tau,  z=log(tau_*/tau),
    C_tau(y)=K_a(y)k(y)/z,       m_tau=int C_tau(y)dy,
    W=V+Y,                    F=X+tau W.                  (CBR2)

Take h_out=1 and no Gaussian floor. The positive reference kernel itself
provides the smooth positive output at each positive tau floor. Define

    dN=dM_t(dx,dv,di)g(v)C_tau(y)dy,
    p_i(f)df=N(F in df,I=i),  u=p_1/(p_0+p_1),
    R=E_N|I-u(F)|^2.                                      (CBR3)

The fixed A is selected below. Uniformly for 0<tau<=H,

    0<m_-<=m_tau<=m_+<infinity,
    int |y|^p C_tau(y)dy<=C_p,  0<p<m_k.                 (CBR4)

The upper bounds follow from K_a(y)<=C(a^(1/sigma)+|y|)^(-d),
the logarithmic inner mass, and the integrable tail of |y|^p k(y).
For the mass lower bound, when a is small integrate the ages between
a and a fixed small positive number: P_b k(0) has a positive lower
bound there, and the resulting logarithm is comparable to z. The
remaining compact range of tau has a positive minimum. These constants
may depend on the fixed A and H, not on the fine floor.

Thus the observation mass at a parent is exactly m_tau g(v), and
under the original population, for any fixed sufficiently small p>0,

    E_N|F-X|^p<=C tau^p.                                (CBR5)

Here |F-X|^p<=C tau^p(|V|^p+|Y|^p); |V|^p g(V) is bounded and
the original population mass is structural. The unchanged sharp
decoder therefore retains its linear ordinary fidelity and constant
native fine budget under CBR3. The literal product-birth floor follows
from the same compact positive-kernel argument as IRA.

The zero Gaussian choice is legitimate on every fixed positive tau
prefix. The output kernel is

    tau^(-d)g(v)C_tau((f-x)/tau-v).

RKP's first two K_a derivative estimates and the bounded relative
derivatives of k give uniform relative first and second f derivatives
on that prefix. Positive mixtures preserve them. Hence the two colored
densities are smooth and positive when their color mass is positive;
the posterior has uniformly bounded first two derivatives there.
The paired-small physical action, finite-large receiving action and
kernel-L1 time derivative are then justified directly as in IRA/PRC-L.
One-color times use the usual constant-posterior convention. This
does not assume regularity of q or of the unsmoothed physical density.

## 2. A centered-k kernel still pays the full physical current

For every original frozen increment-even row q in the structural
ellipticity interval, the RKP proof gives

    -L_q^v[g(v)K_a(W-v)k(W-v)]
       <=C_0 g(v)K_a(y)k(y)+(C_1/a)g(v)p_a(y)k(y),
    y=W-v.                                                (CBR6)

Here is the additional check relative to RKP. On the central region
|y|<=K_*a^(1/sigma), k and its translated relative derivatives are
bounded above and below at the relevant small scale. The paired
central estimate is unchanged. On the intermediate small region,
incoming marks w=y-y' with a^(1/sigma)<=|y'|<=|y|/2 retain the same
positive logarithmic K_a mass; k(y') and k(y) are uniformly comparable
there. The lower-row incoming term therefore still dominates the
paired inner and full outgoing terms once K_* is large. On the
remaining region use a fixed small physical cutoff: both K_a and k
have bounded relative derivatives locally, and retain all outer
incoming terms with their positive sign. This gives the bounded
C_0 term. Every large physical receiver remains in the generator.

The exact physical current at fixed Y is formed with physical ground
G(v)=g(v), because k(Y) is independent of v in that representation.
Shifting the reference variable in its complete incoming term gives
the left side of CBR6, frozen at the ORIGINAL sender V. Thus

    J<=C_0R+C_1 L_a/(a z),
    L_a=E_(M_t) int p_a(y)g(V)k(y)|I-u(F)|^2dy.            (CBR7)

The source and posterior are not recomputed during this shift.
The constant-core split of RKR applies with the simpler physical
ground g(V), retaining fixed fractions of

    D_sm=E_N int_(|w|<=1)q(w)g(V+w)/g(V)
                                  |u(F+tau w)-u(F)|^2nu(dw),
    R_lg=E_N int_(|w|>1)q(w)g(V+w)/g(V)
                                  |I-u(F+tau w)|^2nu(dw). (CBR8)

## 3. Exact centered-ground current and its sign

The complete reverse-time identity is

    R'=J-S+R/(tau z)-(sigma+1)L_a/(tau z)-D_c/tau,
    D_c=E_N[Y.grad log k(Y)|I-u(F)|^2].                  (CBR9)

Indeed d_tau K_(A tau)=-p_a/tau, and
div_y(yK_a(y)k(y))=sigma p_a(y)k(y)+K_a(y)y.grad k(y).
The reference transport contribution is integrated by parts in y.
The centered weight derivative is essential and is included in D_c.

For CBR1 this reaction has a fixed sign and a bounded score:

    chi(y):=-y.grad log k(y)=m_k |y|^2/(1+|y|^2),
    0<=-D_c=E_N[chi(Y)|I-u(F)|^2]<=m_k R.               (CBR10)

Choose one structural A sufficiently large for the residual-row
version of CBR6. Combining the constant core with CBR9 gives

    R'<=C R-S+R/(tau z)-c_L L_a/(tau z)
                         -c_sm D_sm-c_lg R_lg-D_c/tau,  (CBR11)

with c_L,c_sm,c_lg>0 structural. This applies to any positive
population continued by the SAME original q, with its actual source
term S, whenever the fixed-prefix masses and displayed integrals are
finite. It is not restricted to the original first-source population.

## 4. The centered reference receiver is a genuine finite half-channel

The desired natural receiving kernel is simply C_tau(y)dy, independent
of the sender. Its whole original-even completion can be taken as

    a_ref(v,y)dy
      =[g(v)/g(v+y)+g(v)/g(v-y)] C_tau(y)dy.             (CBR12)

The first natural receiving half is C_tau(y)dy. The reflected natural
half is C_tau(y)g(v+y)/g(v-y)dy and is retained. Uniformly in tau,

    a_ref(v,y)|y|^(d+sigma)<=C/z,
    int a_ref(v,y)dy<=C,
    int a_ref(v,y)g(v+y)/g(v)dy<=C.                    (CBR13)

For the coefficient use g(v)/g(v+y)<=C<y>^(d+sigma),
K_a(y)<=C|y|^-d, and the bounded function
|y|^sigma<y>^(d+sigma)k(y). The exponent in CBR1 is more than enough.
For either total rate use the corresponding polynomial ground-ratio
bound and the complete moments of C_tau. A structural small multiple
of the WHOLE channel fits a reserved original lower-row fraction.

Consequently, for a nonnegative bit value h_i and its native centered
curvature,

    int C_tau(y)h_i(t,x,v+y)dy
               <=C h_i(t,x,v)+(C/z) A_g h_i(t,x,v).    (CBR14)

The whole natural receiving identity proves this: its rate is bounded,
and its even original coefficient is at most C/z. The desired half
is bounded by the whole nonnegative receiving integral. This proves
the SAME-field receiving budget for the centered observation directly,
including all reference ages and tails. The same argument applies to
|B-i| for a bounded SAME native field B.

## 5. Balanced physical births retain their output after fresh sampling

For the current posterior u define

    r_0(f)=u(f),  r_1(f)=1-u(f),
    a_post(f)=p_0(f)p_1(f)/(p_0(f)+p_1(f)).

Choose a nonnegative rate beta=beta(T,tau), bounded on each fixed
positive prefix. Introduce the actual physical source at the SAME x,
new physical velocity W and immutable bit i by

    B_i(dx,dW)
       =beta int M_i(dx,dv) [g(v)/g(W)] C_tau(W-v)
                                          r_i(x+tau W)dW. (CBR15)

This is a positive source, not a replacement of the subsequent q law.
The source is the selected desired half of CBR12, with its scalar
rate beta displayed. When beta is large, it is not asserted to fit
within the original control margin as a new generator coefficient.

Its receiving-g weighted RAW focal output F_0=X+tau W has density

    (g B_i)(F_0 in df)=beta p_i(f)r_i(f)df
                      =beta a_post(f)df,   i=0,1.       (CBR16)

In particular the two colors are exactly balanced at the raw output,
and the complete receiving-g weighted birth mass is

    sum_i int g(W)B_i(dx,dW)=2 beta R.                 (CBR17)

Now observe this child using a fresh INDEPENDENT copy Y' with the
same finite kernel C_tau. Its new output is F_1=F_0+tau Y'. Let
C_tau^out(f)=tau^(-d)C_tau(f/tau). Because this is one common additive
postprocessing of the raw output, BOTH source output densities equal

    s_0(f)=s_1(f)=beta(C_tau^out*a_post)(f).             (CBR18)

No reference correlation remains hidden in this step. The source
measure has been physically moved to W so that its raw focal output
already equals the old observed F. This is why BCP12's independent-
resampling product does not apply to this new construction.

Against the SAME current posterior u, the literal birth loss satisfies

    S_add=beta int(C_tau^out*a_post)(f)
                                  [u(f)^2+(1-u(f))^2]df,
    beta m_tau R/2 <= S_add <= beta m_tau R.            (CBR19)

Its own source Bayes risk is exactly beta m_tau R/2. The estimate
CBR19 does not require a posterior refit, equality with a future
posterior, or any field approximation.

## 6. The resulting current cancellation is exact on positive prefixes

Use CBR15 as a self-consistent additional source of the total current
population, so p_i,u,R in CBR15 refer to that SAME total population.
Keep the original literal first-product births as well. Set

    beta(T,tau)=2m_k/(m_- tau).                         (CBR20)

CBR10 and CBR19 then give S_add>=-D_c/tau. Thus the COMPLETE current
CBR11 becomes

    R_tot'<=C R_tot-S_orig+R_tot/(tau z)
          -c_L L_a/(tau z)-c_sm D_sm-c_lg R_lg.          (CBR21)

All forms and the posterior belong to the total population, and the
original physical q is unchanged. The literal original source floor
is predictor-uniform and so still applies to its source term S_orig.
Starting from zero before the first birth, the critical integrating
factor yields a lower bound c/z for this AUGMENTED population on
each fixed fine prefix. This is an auxiliary lower bound, not yet a
contradiction to the native fine theorem for the original population.

The construction is finite on every positive prefix. CBR13 and r_i<=1
give an unweighted birth-mass bound C beta M_t(1), so the original
conservative continuation and Gronwall give finite total mass there.
Equivalently, in the receiving-g weighted space the birth map has
mass 2 beta R. It is locally Lipschitz in the two colored weighted
total-variation norms: the observation map is bounded, and
p'|u-u'|<=|p-p'|+|p_1-p'_1| controls the balanced factors. The bounded
original ground potential makes its weighted semigroup bounded.
Picard iteration therefore supplies the positive mild feedback
population on every fixed prefix. Standard cutoff approximations
give the same construction before the full current passage.

## 7. What is and is not inherited by the new population

Let P(t)=int g(V)dM_tot(t). The original ground potential gives the
exact weighted-mass ledger

    P'(t)=int (L_q g)(V)dM_tot(t)
              +int g dB_orig(t)+2 beta(t)R_tot(t).      (CBR22)

Hence |L_qg|<=C g bounds P by the time integral of the ORIGINAL
birth mass plus the total balanced risk-selected birth mass. For
beta=C/tau, the latter is C int R_tot dz. Its boundedness would
follow from the desired augmented fine budget, but does not prove
that budget. The unweighted bound from Gronwall can grow rapidly
with the fine prefix and is not a structural uniform bound.

The exact same-field birth-value estimate is also explicit. By
CBR14 and r_i<=1,

    sum_i int g(W)h_i(t,x,W)B_i(dx,dW)
       <=C beta int g(V)[h_I(t,X,V)+K(t,X,V)/z]dM_t.    (CBR23)

For the ORIGINAL population, its native work bounds make CBR23
vanish on every fixed prefix, but for beta=C/tau a direct horizon
integration costs up to C d_j log(H/tau_f). This is not a uniform
linear fine-budget estimate as the logarithmic range grows. For the
TOTAL feedback population, the original native work bounds have
not yet been transferred at all. Its extra descendants may amplify
the sharp-decoder error even when their instantaneous weighted
birth mass is controlled.

The feedback population is also a FAMILY depending on the artificial
terminal time T (and on the chosen positive prefix), because C_tau
and r_i do. The original horizon-to-physical-time layer cake used one
common original M_t. A fine theorem for this new family must justify
that integration as well; a bound for each fixed T is not silently
substituted for the original common-population statement.

Thus the new result repairs the correlated birth realization and
gives a rigorous physical source/current cancellation. It leaves
one concrete native obligation: establish the original constant
fine risk budget, with linear native power, for the self-consistent
CBR15/20 population, or replace that feedback by another paid
source construction retaining CBR19. Neither original-population
mass bounds nor BCF's bounded-mass criterion alone supplies it.
The exact target remains unresolved.

Exact dependencies:

- IRA v1, `7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`.
- RKP v1, `d2e192bdf1acc218c770f314434f07260a7b53a8`.
- RKR v1, `bab46f6afa2c623590d1bcb012530cd2bbad71a4`.
- RFM v1, `1951095a5668be709884e1e06e2d21cfcbed7d55`.
- BCP v1, `0e45c9f2b441592c7095ef49ecd4ad0278c4c13b`.
- BCF v1, `80a67b048a902066f9b93f709791dbce9afd14cf`.
- TGS v1, `68af9ef1ce1eaaeb3cc2671706463ecf7b1463e5`:
  whole-reward bit values and actual subsequent continuation.

Provenance: root proposed centering k on Y and the divided-ground
physical birth. This author reconstructed the centered current,
whole-channel bounds, exact postprocessing balance, Student-score
cancellation and the stated mass/native-fidelity limitations.
