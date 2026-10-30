# A fixed transverse actual source has linear recent-carrier escape

Date: 2026-10-30. Author: /root/age_entropy.
Status: complete auxiliary proof; independent reconstruction requested.
This strengthens CSV's qualitative escape by retaining only uniformly
transverse actual receiving marks. It pays a fixed-source entropy term,
not the unresolved spatial entropy production or the target.

## TSE1. Fix one compact hyperplane carrier and one actual subsource

Use the actual bounded-jump GMS law on [0,T], its selected compact even
increment channel q Gamma(w)dw, count N, W=2^(-N), and whole population
mu_t=E[(2-W_t)delta_(Z_t)]. Keep its WHOLE equation and denominator.
The channel density Gamma is positive throughout the ball |w|<R0 and
zero outside that ball. Its coefficient is dominated by the actual row.

Suppose the PSH singular base component has positive source mass.
Choose a compact positive-source set E in an interior time strip on
which the hyperplanes are

    H_z={v:n(z).v=b(z)},      |n(z)|=1,

with n and b continuous on E, as in CSV. The old conditional phase
population is supported in H_z at m-almost every z in E. Fix

    0<delta<R0/4.

Choose B<infinity so the original W-weighted source on E restricted to
incoming |V|<=B has positive mass. Such a B exists by monotone
convergence from the positive full source. Retain only actual births
whose departure base z lies in E, whose incoming velocity has |V|<=B,
and whose original selected increment w obeys

    |n(z).w|>=delta.                                (TSE1)

The source measure is exactly

    S_tr(dt,dx,dv')
       =(q/2)1_E(t,x) E[W_t 1_(|V_t|<=B)delta_(X_t)(dx)
            integral Gamma(w)1_(|n(t,x).w|>=delta)
                                  delta_(V_t+w)(dv')dw]dt.     (TSE2)

This is a restriction of the actual positive marked birth measure; no
new postbirth dynamics or row is chosen. Its total mass L is positive.
Its base lambda_tr satisfies lambda_tr<=lambda<=A0 m, where A0=q/2.

Indeed c_delta(n)=int Gamma(w)1_(|n.w|>=delta)dw is continuous and
strictly positive on the compact unit sphere, hence is bounded below
by a positive constant. The conditional receiver can be written

    B_tr,z=pi_z^(W,B)*Gamma_(n(z),delta),
    Gamma_(n,delta)(w)
        =Gamma(w)1_(|n.w|>=delta)/c_delta(n).         (TSE3)

The incoming conditional law is bounded by B and supported on H_z.
Thus every admitted receiving velocity V^+ obeys

    |V^+|<=B+R0,
    |n(z).V^+-b(z)|>=delta.                         (TSE4)

The normal receiving density has a finite bound uniform in z. All
source velocity moments are bounded, and its weighted moment matrix
int exp(-|v|^2)(1,v) tensor (1,v) B_tr,z(dv) has a UNIFORM positive
lower eigenvalue. For the latter assertion, Gamma_(n,delta) contains a
uniformly positive density on the ball of radius R0/8 centered at
(R0/2)n: throughout this ball |n.w|>=3R0/8>delta and |w|<=5R0/8.
The affine quadratic integral over that ball is uniformly positive
for unit affine coefficients and |V^-|<=B; the exponential weight is
bounded below on |V^+|<=B+R0. Thus the fixed full-rank source premise
used by RSE is retained, with no vanishing receiver radius.

## TSE2. Actual short-time velocity increments have a uniform tail

For every admitted actual postbirth history and every eta>0 sufficiently
small compared with the fixed cutoff,

    P(sup_(0<=a<=h)|V_(r+a)-V_r|>eta | birth history)
                      <=C h eta^(-sigma).           (TSE5)

The bound may be capped by one. It follows directly from the upper
stable row bound and increment evenness: marks larger than eta/4 have
rate at most C eta^(-sigma); on their complement the compensated
velocity martingale has quadratic variation at most
C h eta^(2-sigma), and the L2 maximal inequality gives the same tail.
Symmetry removes the annular drift. The argument works conditionally
at each actual selected birth stopping time and then under its weighted
birth disintegration. It does not require a spatial Markov semigroup
or a new continuation law.

## TSE3. Good postbirth paths cannot occupy E at small ages

Let nu_h be the actual normalized recent cohort of the FIXED source
(TSE2), with enough remaining horizon, and N_h its base projection.
As always its mass is L and h nu_h<=mu. Define

    omega(r)=sup_(z,z' in E, |z-z'|<=r)
                 [(B+R0)|n(z)-n(z')|+|b(z)-b(z')|],
    C0=1+B+R0+delta/4.

Continuity on the compact E gives omega(r)->0. Choose h0>0, fixed once
and for all, below the initial/terminal time margins and so that

    omega(C0 h0)<=delta/4.                          (TSE6)

Consider a birth at z=(r,x) in E and its receiving velocity V^+.
On the event sup_(a<=h)|V_(r+a)-V^+|<=delta/4, for h<h0 the entire
base path stays within distance C0 h of z. If a later occupied base
point z_a belongs to E and its velocity satisfies the old hyperplane
constraint, then

    |n(z).V^+-b(z)|
       <=|n(z)-n(z_a)||V^+|
           +|V^+-V_(r+a)|+|b(z_a)-b(z)|
       <=omega(C0 h)+delta/4<=delta/2,              (TSE7)

contradicting (TSE4).

The hyperplane constraint is only an OCCUPATION statement. This is
sufficient: h nu_h<=mu implies, after source/age Fubini, that it holds
for source-almost every original continuation at Lebesgue-almost every
age at which its base lies in E. Thus on the displayed good event the
time spent in E during (0,h) is zero. No assertion about every hitting
time, an exceptional instantaneous visit, or a pathwise trace on E is
needed or made.

Integrate this conclusion against the actual finite source and use
(TSE5) with eta=delta/4. It follows that

    e_h:=N_h(E)
       =integral S_tr (1/h) E int_0^h 1_E(z_a)da
       <=C L h delta^(-sigma),       0<h<h0.        (TSE8)

This is a linear bound for one FIXED positive full-rank receiver and
one FIXED compact carrier. Its constant and h0 may depend on delta,
B, E and its continuity modulus, but not on h or any observation width.

## TSE4. Integrable positive logarithmic and power birth terms

Use the isotropic finite-variance observation p_R from IMO, 0<R<=1,
at the EXACT physical base. Set m_R=p_R*mu, n_h,R=p_R*nu_h,
r_h,R=n_h,R/m_R, and S_tr,R=p_R*S_tr. The recent old-fiber domination
still puts each positive recent conditional probability on H_z when
z in E. HSC's normal-distance ratio envelope applies with the bounded
normal receiving density from TSE1.

The exponential envelope estimate in CSV3 therefore holds for this
source with the same permissible small exponent

    theta=1/[12(d+3)]>0.

CSV4's proof does not require positivity of the recent base density:
where that density is zero, r_h,R=0 and its positive tests are zero.
Applying that proof and (TSE8) gives

    sup_(0<R<=1) int S_tr,R log_+ r_h,R
                       <=C e_h^theta<=C h^theta.   (TSE9)

In particular the positive truncated birth contribution divided by h
is integrable down to zero age, uniformly in R AFTER the required
fixed-parameter removal of base observation.

There is also a useful power version. For every fixed 0<a<=theta,
Cauchy--Schwarz and the same exponential envelope yield

    int S_tr,R r_h,R^a
       <=[int lambda_tr q_h^(2a)]^(1/2)
                                     [int S_tr,R exp(2aU_R)]^(1/2)
       <=C_a e_h^a<=C_a h^a,                       (TSE10)

uniformly in R. Thus the positive source term for the power entropy
H_p=int m_R r_h,R^p, with p=1+a, is at most

    (p/h)int S_tr,R r_h,R^(p-1)<=C_p h^(p-2),       (TSE11)

which is integrable near zero because p>1. The constant does not
come from a shrinking source or a changing marking rate.

At each fixed h,R, positive base smoothing can be removed by HSC7,
since S_tr,R<<mu_R and the cap is finite. The same passage can be
integrated on any fixed positive age interval. This is the same
ordered-limit statement as HSC/CSV; TSE8 does NOT control N_h of a
simultaneously shrinking neighborhood of E.

## TSE5. Exact scope

The transverse restriction is a real strengthening of the retained
source selection. It need not retain RSC's strictly positive recent
mass on E: its eligible marks exclude a whole small-normal-increment
region, so the all-small-mark positivity argument no longer applies.
All positive birth estimates above explicitly handle zero recent mass
and do not require that assertion. No undefined conditional KL is used.

This source still has positive mass, a bounded base coefficient, actual
history-preserving continuations, uniformly bounded receiving velocities,
and a uniformly positive full-rank moment matrix. Its recent mass on
the compact hyperplane carrier is O(h), and its positive entropy source
has an integrable age budget. These are fixed-source facts compatible
with the RSE contradiction route.

The spatial transport logarithmic gradient, the singular conditional-
current trace, and removal of spatial observation on a heat trajectory
remain unproved. In particular (TSE7) is an occupation escape estimate,
not a boundary-flux sign theorem; exceptional hitting times were not
controlled. The unrestricted Holder target is not resolved here.
