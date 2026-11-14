# Fixed-prefix posterior mean potentials preserve vanishing native errors

Date: 2026-11-14 UTC. Author: /root.
Abbreviation: **PME**, version 1.
Status: auxiliary uniform-integrability estimate; exact-file audit requested.

The denominator potential in RBE's two-copy identity is an output
conditional mean. It multiplies a conditional field error. This product
does not require a new pointwise field trace: on every fixed positive
prefix it is paid by a compact-output lower bound and a full-tail
potential estimate. The constants may deteriorate with the fine floor.
This estimate does not supply a new sign for the original risk current.

## 1. The unchanged native source and observation

Use the ORIGINAL conservative first-product population

    M_t=int_a^min(t,b) B_s P^q_(s,t) ds,
    B_s(dx,dv,di)=m_(s,i)(dx) r_0(v)dv,
    r_0(v)=c<v>^(-d-sigma).                            (PME1)

The birth positions lie in one fixed compact set, the total birth mass
is structural, and q is the actual original-even row in [lambda,Lambda].
The native continuation retains the true exit bookkeeping in the field;
the phase law in PME1 is the conservative continuation used by IRA/RBE.
No posterior survivor selection is introduced. Write m(t)=M_t(1).

Fix a finite positive prefix tau_f<=tau<=H and the original bounded T
strip. Put t=T-tau, a_ref=A tau, z=log(tau_*/tau)>1. Keep A fixed,
0<=epsilon<=1, and the actual IRA weights

    g(v)=<v>^(-d-sigma),
    k(w)=exp(-<w>^beta),  h(f)=exp(-<f>^beta), 0<beta<1.

At a displayed output f and Gaussian latent Z set

    W=(f-X-epsilon Z)/tau,  Y=W-V,
    H_0=tau^(-d)g(V)K_(A tau)(Y),
    n_i=h(f)k(W)H_0 M_(t,i)/z,
    p_i(f)=int n_i dP_Z,  p=p_0+p_1.                  (PME2)

These are exactly RBE16 and RBE22; F and Z have not been added to the
physical observation. Z is integrated before the posterior is formed.
The full forward potential is

    ell=ell_0+ell_k-1/(tau z),
    ell_0=(sigma+1)p_(A tau)(Y)/(tau K_(A tau)(Y))
          +L_q^v[g(v)K_(A tau)(W-v)]/(g(V)K_(A tau)(Y)),
    ell_k=Y.grad log k(W)/tau.                         (PME3)

For p>0 let bar_ell(f)=E_N[ell|F=f]. The statements below also hold
for either component ell_0 or ell_k separately. At m(t)=0 all measures
are zero and we use the zero convention.

## 2. A mass-relative compact lower bound, including the early source edge

For some fixed 0<r<min(1,sigma), uniformly in t and the native stage,

    int (|X|^r+|V|^r)dM_t <= C m(t).                  (PME4)

Indeed each literal birth has the same finite r-moment in velocity
and bounded position. The original small compensated velocity jumps
have bounded quadratic variation on the fixed horizon. Their maximal
r-moment is bounded by their L2 maximal estimate. The original large
jumps have finite r-moment because r<sigma; for r<=1 the r-power of
their absolute sum is bounded by the sum of the r-powers. The bounded
predictable row pays that sum. Finally X=X_S+int V supplies its bound.
These estimates are uniform for each birth separately, so integration
in the positive source gives PME4 with m(t), not just total birth mass.

Choose a structural phase ball containing at least m(t)/2 of M_t.
On this ball, |f|<=R, |Z|<=1, tau_f<=tau<=H and epsilon<=1, all
arguments of the positive factors in PME2 remain in compact sets.
The Gaussian event |Z|<=1 has fixed positive mass. Thus

    p(f)>=c_(tau_f,R) h(f)m(t),   |f|<=R.              (PME5)

This does not require either color to have an individual lower mass
at the displayed t. The factor m(t) cancels in conditional ratios;
there is no failure as t decreases to the first birth edge a. We make
no lower-density assertion for the unsmoothed actual phase law.

## 3. Full-tail absolute numerator estimates

Define the nonnegative output density

    A_abs(f)=sum_i int |ell| n_i dP_Z.                 (PME6)

At fixed tau_f>0,

    A_abs(f)<=C_(tau_f) h(f)m(t)       for every f,     (PME7)

and, with eta_R=sup_(|f|>R) h(f) tending to zero,

    int_(|f|>R) A_abs(f)df
       <=C_(tau_f) eta_R [1+1/(tau z)]
                                      int g(V)dM_t.  (PME8)

Here and below constants include the fixed coarse horizon and A. These
bounds retain every physical and reference mark.

For PME7, at the fixed age floor K_a and its first two derivatives
are globally bounded. The same is true of g and its derivatives.
Original increment evenness therefore bounds the small paired part
of L_q[g K_a] by a uniform C2 bound times int_(|w|<=1)|w|^2 nu(dw).
The whole large part is bounded by its finite rate times the bounded
test. The p_a term is bounded. For the reaction numerator, K_a(y)|y|
is bounded on |y|<=1 at the age floor and at most C|y|^(1-d)<=C
on |y|>1; grad k is bounded. The Jacobian, z and tau factors are
bounded on the fixed prefix. This proves PME7 after integrating M_t,Z.

For PME8, retain the output factor eta_R and change f to
X+tau W+epsilon Z in the remaining integral. The Jacobian cancels.
The lower-age term uses int k(W)p_a(W-V)dW<=1. The terminal reaction
uses the proved full-tail IRA16 bound

    int K_a(y)|y||grad k(V+y)|dy<=C.                   (PME9)

For the physical term the needed bound is

    int k(W)|L_q^v[g(v)K_a(W-v)]|_(v=V)dW
                                        <=C_(tau_f) z g(V). (PME10)

To check it, first keep a positive symmetric physical cutoff. For
small marks, the fixed-floor relative first and second derivative
bounds of K_a, the bounded relative derivatives of g, and their
bounded translations over |w|<=1 give

    |delta_w^2[g(v)K_a(W-v)]|
                    <=C_(tau_f)|w|^2 g(v)K_a(W-v).

Integration in W uses IRA5, int K_a(W-v)k(W)dW<=Cz. For large marks
the absolute receiving and sending terms have respectively the two
reference centers V+w and V. Apply the same convolution bound at
both centers, then the full Student tail bound

    int_(|w|>1)g(V+w)nu(dw)<=C g(V).

This proves PME10 and its uniform cutoff passage. The relative
derivative bounds used here are the integrated stable-kernel bounds
already proved in SVS/PLP; at a fixed a>=A tau_f their constants are
finite. No derivative of q or source/receiver symmetry is taken.
Finally the clock term uses the normalized IRA mass bound. These
calculations prove PME8 with its displayed factor 1/(tau z).

Combining PME5 and PME7 gives

    |bar_ell(f)|<=A_abs(f)/p(f)<=C_(tau_f,R), |f|<=R.  (PME11)

This is a compact-output bound for a CONDITIONAL MEAN. It does not
bound the individual hidden-state potential ell uniformly.

## 4. Multiplication of a vanishing output-conditional error

Let E(f)>=0 be any measurable output error density satisfying

    E(f)<=C_e p(f),
    int_T int_(tau_f)^H int E(f)df d tau dT<=C_e d_j.  (PME12)

For every deterministic bounded nonnegative weight omega(T,tau),
including the critical weight z exp(-C tau) on this fixed prefix,
PME8 and PME11 imply

    int omega |bar_ell(f)| E(f) df d tau dT
       <= C_(tau_f,R,omega) d_j
                              +C_(tau_f,omega) eta_R. (PME13)

On the compact output set use PME11 and PME12. On its complement,
|bar_ell|E<=C_e A_abs, and use PME8 and the structural population mass.
The original fields and posterior never change in this split.

Consequently the left side tends to zero after the native errors are
removed at fixed alpha, then alpha tends to zero, and finally R tends
to infinity, all at this fixed positive prefix. Equivalently, for each
desired tolerance and fixed prefix choose R first, then the native
parameters. There is no claim uniform in a growing fine prefix. In
particular PME13 cannot be silently inserted on tau_f=exp(-alpha^-r)
without controlling its floor constants.

## 5. The exact opposite-color pair denominator term

Let B be the SAME native [0,1]-valued field on its prereward strip,
with the established value fidelity

    int g(V)|I-B(t,X,V)|dM_t dt<=C d_j.                (PME14)

The IRA T strip is before the fixed future reward, so this near-I
version is the relevant one. A field that approximates A(t)I on a
different strip must retain that factor and is not covered by replacing
A(t) with one.

At the same observed f form RBE's actual opposite-color pair Pi and
put H_B=B(t,X_1,V_1)-B(t,X_0,V_0). Its defect density is

    E_pair(f)=int [1-H_B^2]dPi_f.                     (PME15)

Since 0<=B<=1, 0<=1-H_B^2<=1. Also

    1-H_B^2<=2[B(t,X_0,V_0)+1-B(t,X_1,V_1)].

The two pair marginals are n_0 u and n_1(1-u), bounded by n_0 and
n_1. Thus E_pair<=p/4 and its integral is bounded by twice the
original N field error. IRA5 bounds that error by C times PME14.
It satisfies PME12. Hence the previously isolated denominator term

    int omega bar_ell(f) int [1-H_B^2]dPi_f df d tau dT

vanishes in the fixed-prefix native limit just specified, with its
sign or absolute value. The denominator derivative has been retained
and paid; it has not been deleted from the exact pair equation.

This does not change the total risk balance. In particular it does
not identify the fields at two different parent spatial points, prove
terminal bridge coalescence, or give a favorable sign for the surviving
terminal-ground reaction. A closing use must exhibit an additional
signed estimate after this normalization error has been removed.

Exact inputs: IRA `7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`;
RBE v1 `4b0ab86d1c1b91b6762a6d1ffba6a3ef03f7d9a6` and root audit
`7ae092174a7c6453cdb2cbb5d9a839107d8b1ebb`;
PLP `e1fd82f6d88049969eaee1acc275396d9693b65e`;
NGB v2 `2c07b3240b5265ba83bfe59e03f373e114d57ef8`.
Independent_route isolated the denominator conditional-error product;
the mass-relative compact bound and full-tail payment above were
derived here by /root.
