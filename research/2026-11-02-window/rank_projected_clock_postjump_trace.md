# Actual forward increments identify the projected clock's postjump trace

Date: 2026-11-02. Author: /root/rank_source.
Status: new auxiliary equality refinement of EJC/MEL; independent
audit requested. All age limits retain their displayed order.

## PJP1. Scope and the actual forward test

Use PCA's same selected actual law, one fixed true source B and its
continuous projected clocks C_ell^B. Along PCA4's weak subsequence,
their terminal values and time-space processes converge weakly in L2
to the possibly cadlag adapted intrinsic clock C^B, with

 sup_ell E[C_ell^B(T)^2]<infinity,
                    nu_(C^B)=beta_B^I.                (PJP1)

Let A be a fixed finite genuine source label, possibly B itself. Its
rate is bounded, and its count N^A has all finite moments. A bounded
continuous nonnegative mark weight f gives the normalized age tag

 U_h^f(t)=h T_h^f(t)=sum_(tau<=t,A)e^(-(t-tau)/h)f(W_tau).

Fix h>0 and a smooth compact phase-time test phi. Define

                   F_h(t)=U_h^f(t)phi(t,Z_t).         (PJP2)

This is an ACTUAL adapted cadlag test. The posterior right germ will
be related to it only through the paid RCT/SCF identity at each ell.

## PJP2. Uniform right-average freezing against the projected clocks

At any stopping time S, exact tag evolution gives, for 0<r<=1,

 |U_h^f(S+r)-U_h^f(S)|
       <=(r/h)|U_h^f(S)|+||f||[N^A_(S+r)-N^A_S].     (PJP3)

The count increment has conditional mean at most C r. The bounded
jump row and uniform bracket give

 E_S|V_(S+r)-V_S|<=C sqrt(r),
 E_S|X_(S+r)-X_S|<=r|V_S|+C r^(3/2).                (PJP4)

Global Lipschitz bounds for phi and the product difference in PJP2
therefore imply the sufficient estimate

 E_S|F_h(S+r)-F_h(S)|
         <=C_h sqrt(r)(1+N^A_S)(1+|V_S|).             (PJP5)

All expectations use the REAL continuation after S. The constant
may depend on fixed h, f and phi. Alternatively, Ito's formula for
the smooth compact test gives the stronger right side
C_h(sqrt(r)+r)(1+N_S): its kinetic generator v phi_x is bounded
on the velocity support, and its jump drift/bracket are bounded.
The weaker displayed bound suffices in the inherited H6 scope.

For any adapted increasing clock L with bounded terminal L2 norm,
sample its inverse levels. They are stopping times; a sampled atom
uses the postjump state. Applying PJP5 and integrating levels yields

 E integral |F_h(s+r)-F_h(s)|dL_s
   <=C_h sqrt(r) E[(1+N_T^A)(1+V_T^*)L_T],           (PJP6)

where V_T^*=sup_(s<=T)|V_s|. H6 and the source count moments make
(1+N_T^A)(1+V_T^*) square integrable. Thus PJP1 pays PJP6 uniformly
for L=C_ell^B and for L=C^B. The inverse levels belong to the actual
first-path filtration; no partner future is revealed.

Set F_(h,delta)(s)=delta^(-1) integral_0^delta F_h(s+r)dr. Work
with the compact time support buffered from T and delta below that
buffer, or on a slightly longer fixed horizon. Integrating PJP6 gives

 sup_ell E integral |F_(h,delta)-F_h|dC_ell^B
                         <=C_h sqrt(delta),           (PJP7)

and the same estimate for C^B. This stochastic right-continuity
estimate is the extra input unavailable in deterministic weak
Stieltjes convergence alone.

## PJP3. Pass the weak clock limit at fixed h

For fixed delta, the future average is pathwise absolutely continuous,
with derivative [F_h(s+delta)-F_h(s)]/delta. Its derivative and
endpoint values are valid L2 random tests, bounded by a constant
times N_T^A/delta. Integration by parts and PCA's time-space and
endpoint weak L2 convergence therefore give

 lim_(ell->0) E integral F_(h,delta)dC_ell^B
                         =E integral F_(h,delta)dC^B.

Use PJP7 and then let delta decrease to zero. The result is the exact
fixed-h limit

 lim_(ell->0) E integral U_h^f(t)phi(t,Z_t)dC_ell^B(t)
                 =E integral U_h^f(t)phi(t,Z_t)dC^B(t). (PJP8)

The right side uses the actual POSTjump value; C^B need not be
continuous. Smooth compact phase tests identify the finite measures
below. No nonsmooth state test is inserted into PJP5.

## PJP4. Exact atom measure and the genuine coin factor

MEL5 identifies the left side of PJP8, at fixed h, with
integral h g_h^f phi d beta_B^I. Now let h decrease to zero.
The coherent marked entrance kernel gives the source L1 limit.
On the right, the finite A count makes U_h^f(t) tend to f(W_t)
at A births and to zero elsewhere. Domination by
||f|| ||phi|| N_T^A C_T^B is integrable. Consequently

 integral phi [integral f(w)kappa_src^A({0},dw)]d beta_B^I
       =E sum_(tau A-source) f(W_tau)phi(tau,Z_tau)Delta C_tau^B.
                                                               (PJP9)

This upgrades MEL7 and EJC8 from inequalities to EQUALITIES. The
right-average limit establishes the fixed-h ell limit first; only
after that is h sent to zero. No uniform h-dependent freezing rate
is inferred from PJP7.

For A=B, condition on the full phase path as in EJC5. C^A does not
read the independent A coins. Its annular jump characteristic is
theta_A beta_A^I, and the actual coin probability at a postphase is
p_A=j_A(v-u)/k(t,x,u,v-u). Therefore

       kappa_src^A({0},dw)=p_A theta_A delta_(v-u)(dw),
                    m0^A=p_A theta_A.                (PJP10)

This holds beta_A^I-almost everywhere. Since p_A>0 on the actual
source support, absence of the entrance atom on a source sector is
equivalent to absence there of the limiting clock's simultaneous
A-annular jump characteristic. For different labels A and B,
PJP9 identifies exactly the A-labelled part of the receiver clock's
jump measure. Disjoint physical mark supports give MEL11 again.

## PJP5. The entire entrance kernel is an actual limiting-clock bridge

The fixed-h identity PJP8 identifies more than the atom. Disintegrate
the finite measure

 E integral delta_(t,Z_t)(dt,dz) L_t^A(da,dw)dC_t^B

with respect to nu_(C^B)=beta_B^I. Its total mass is finite because
E[N_T^A C_T^B]<infinity. This gives the actual POST past-age--mark
kernel kappa_(C^B)^A(da,dw) of the limiting clock. PJP8 and MEL5
identify its Laplace--mark transforms with those of kappa_src^A for
all positive rational rates and a countable continuous mark core.
Finite-measure uniqueness, on a common exceptional set, gives

                 kappa_src^A=kappa_(C^B)^A
                              beta_B^I-almost everywhere. (PJP12)

Thus the source ENTRANCE kernel equals an actual POST past kernel
sampled by the limiting projected clock. It remains distinct from
the actual B-source past bridge: the sampling measure on path
histories has changed. Source phase equality alone does not turn
PJP12 into ordinary-source history equality.

## PJP6. The obstruction is identified, not removed

The optional phase-weighted annular count remains compatible with
theta_A=1, hence m0^A=p_A, the own-annulus scalar optimizer permitted
by ARE. This result neither identifies C^A with that count nor makes
theta_A vanish. A continuous C^A would remove the atom, but continuity
remains PCA's jump-energy gate.

The new input is only the actual FORWARD conditional increment bound
of the finite-age tag times a smooth phase test. The posterior right
germ itself is never inserted into that estimate. Constants may
deteriorate with h; no receiving entropy derivative or uniform
small-jump summability has been proved.

Dependencies: PCA80508bd2bfe57a4a20364aa4d33358990e4c7e1e;
EJCa838903debd75c052ef82b83d3cb9f8025403666;
MEL1a2061adbdaa041a832531f504cc2909db0313c6; RCT, SCF and EAM.
