# Actual annular jumps of the projected clock equal the entrance atom

Date: 2026-11-02. Author: /root/rank_source; the decisive bounded
past-label argument was proposed and independently reconstructed by
/root. Status: auxiliary theorem; independent audit requested.

## JGI1. Objects and statement

Fix PCA's source A, its projected continuous clocks C_ell, and any weak
limiting intrinsic cadlag clock C. Retain PJP's actual forward trace
theorem. Let J be the finite set of ALL physical jumps in A's annular
mark support on the buffered source strip I, including rejected source
coins. Write beta_ann for their postphase characteristic measure.

The ordinary incoming graph and the true row give

 beta_src=p beta_ann,
 p(t,x,v)=j_A(v-u(t,x))/k(t,x,u(t,x),v-u(t,x)).        (JGI1)

The conclusion is the pathwise event statement

               Delta C_tau=m0(tau,Z_tau)
                   for every tau in J, almost surely. (JGI2)

Here m0 is EAM's coherent source entrance atom, extended from beta_src
to the equivalent beta_ann measure. It is therefore independent of
which weak PCA subsequence defines C. JGI2 concerns the clock's
physical annular jumps; it does not prove continuity of its remainder.

## JGI2. Bounded past labels require no new posterior formula

Give each actual annular event tau an arbitrary bounded F_tau-
measurable label H_tau. This may depend on the incoming history, the
current physical mark, actual source coins, and the event index.
Let barH(t,z) be its conditional mean given postphase under the finite
annular-event sampling measure. EOS's mixed stopping-rule result
makes the full future conditional law common across these event
indices and labels, given that postphase.

For each positive ell the intrinsic future functional

            integral_(tau,T] exp[-(t-tau)/h]dC_ell(t)

therefore has equal expectation after weighting by H_tau and by
barH(tau,Z_tau). Sum over the actual annular events. Truncation is
legitimate because the absolute sum is bounded by a constant times
N_ann(T) C_ell(T), and the count and clock have bounded L2 norms.

Define the ACTUAL bounded-amplitude tag

 U_h^H(t)=sum_(tau<=t,tau in J) exp[-(t-tau)/h]H_tau.

Since C_ell is continuous, strict versus nonstrict birth endpoints
do not affect its integral. Fubini gives

 E integral U_h^H dC_ell=E integral U_h^barH dC_ell.  (JGI3)

No RTP formula for a history-weighted posterior is being claimed.
Only the actual tag appears. Its exact exponential evolution and
bounded jump amplitudes give PJP's conditional forward increment
estimate, with the annular count's bounded predictable rate replacing
the constant source rate. Thus PJP's weak-clock passage applies to
BOTH sides of JGI3 at fixed h:

                 E integral U_h^H dC
                      =E integral U_h^barH dC.       (JGI4)

The constant phase test one is harmless here: the tag alone has the
needed conditional increment estimate and count domination. No compact
phase cutoff or receiving point-value substitution is necessary.

## JGI3. Isolate a physical jump and identify its state coefficient

The annular count is finite. As h decreases to zero, the integral of
each exponential tail against dC tends to Delta C_tau, including its
postjump atom. The summable bound is N_ann(T) C_T in L1. Thus JGI4
implies

 E sum_(tau in J) H_tau Delta C_tau
    =E sum_(tau in J) barH(tau,Z_tau)Delta C_tau.      (JGI5)

Let d(t,z)=E_ann[Delta C_tau|tau,Z_tau]. It is finite almost
everywhere because sum_(tau in J)Delta C_tau<=C_T. The right side
of JGI5 equals E_ann[H d(tau,Z_tau)]. Since Delta C_tau is
F_tau-measurable, take

              H_tau=sign(Delta C_tau-d(tau,Z_tau)).

Equation JGI5 gives E_ann|Delta C_tau-d(tau,Z_tau)|=0. Therefore

                    Delta C_tau=d(tau,Z_tau)         (JGI6)

at every enumerated annular event outside one probability-zero set.
Only a first event-Palm moment was needed for this final argument.

The characteristic of these annular clock jumps is both
d beta_ann and theta_ann beta_src. Hence d=p theta_ann. PJP10 gives
m0=p theta_ann on the same phase measure. Combining these equalities
proves JGI2, and also the eventwise bound

                    0<=Delta C_tau=m0(tau,Z_tau)<=p(tau,Z_tau).

Thus the exact physical annular jump component of EVERY projected
clock limit is the same intrinsic process

                  J_t=sum_(tau in J,tau<=t)m0(tau,Z_tau).

Its predictable compensator is

 integral_I integral_A m0(t,X_t,u(t,X_t)+w)
                  k(t,X_t,u(t,X_t),w)nu(dw)dt,

bounded above by the source rate times dt. This statement uses the
actual incoming graph under jump compensation; no ordinary graph is
assigned at an arbitrary offgraph clock point.

## JGI4. A useful all-moment bound for projected clocks

The following strengthens PCA's L2 estimate and can be used separately.
For p>1, retain the state-density cap in PCA, writing C_n for the
continuous intrinsic projected clock and D_n for the corresponding
history clock. Their characteristic measures agree, and D_n(T)<=N_I.
For L>0 define

 Phi_L(x)=p integral_0^x min(y,L)^(p-1)dy.

Continuous Stieltjes substitution and SCF's bounded future-tail
transfer give

 E Phi_L(C_n(T))
   =p E integral min(C_n(T)-C_n(t),L)^(p-1)dD_n(t)
   <=p E[min(C_n(T),L)^(p-1)N_I].                   (JGI7)

This requires only the already finite first moment of C_n: the
future integrand is bounded and Phi_L has at most linear growth.
Since min(x,L)^p<=Phi_L(x), Holder yields, with X=E Phi_L(C_n(T)),

 X<=p X^((p-1)/p)(E N_I^p)^(1/p),
                    X<=p^p E N_I^p.

Let L and then the state cap n tend to infinity by monotone
convergence. Uniformly in ell,

                    E C_ell(T)^p<=p^p E N_I^p.       (JGI8)

The weak limit inherits this by lower semicontinuity. Thus all fixed
finite moments are available without requiring corresponding initial
pressure-clock moments. On a deterministic interval the same argument
uses that interval's D increment, but after the source-layer limit
its count moments remain of order interval length. This does not
yield a superlinear continuity criterion or a uniform conditional
stopping-time modulus for C_ell.

## JGI5. The precise remaining clock issue

The decomposition C=J+(C-J) is increasing. Its ordinary physical
annular jumps are now completely identified and independent of the
chosen subsequence. Their mean measure is theta_ann beta_src, with
theta_ann=m0/p. The remainder has phase characteristic
(1-theta_ann)beta_src. It has no jumps at those annular physical events.

There are also no C jumps at physical marks outside A. At every
nonzero physical jump, the incoming ordinary graph holds outside one
almost surely empty exceptional set obtained from a countable finite-
band cover. Its postphase then has w0 equal to that actual mark.
The characteristic nu_C=beta_src gives zero mass to w0 outside A,
so the corresponding C-weighted physical jumps have zero expected
mass. Consequently C-J can jump only at times where the phase is
continuous. This does not itself make C-J continuous.

Nothing here excludes jumps of the remainder at times where the phase
is continuous, proves that theta_ann is zero, or pays a uniform
spatial/rank entropy derivative. The possible value m0=p and theta=1
is still consistent with this theorem. The gain is exact eventwise
identification, obtained from actual bounded past labels and future
uniqueness rather than an unproved right-process selection theorem.

Dependencies: PCA, EOS7--8, EAM, SCF, and
PJP3eb61c90a32efa5d1acb778b856aa16cab8b3d36. JGI4 was also
independently reconstructed by /root/direct_contact before inclusion.

## JGI6. Exact entrance-kernel split and the permitted scalar optimizer

Use the full kernel identity PJP12. Write theta=m0/p on the source
support. The actual annular jump component J has characteristic
theta beta_src. Its conditional actual post past-age kernel is

                 kappa_pre^A+p delta_(0,w0).          (JGI9)

Here kappa_pre^A is the ordinary conditional A-age--mark kernel at
the incoming graph phase (t,x,u(t,x)). To verify JGI9, test a bounded
past label before a physical annular jump. Its jump compensator is
the deterministic Borel row k(t,x,u,w) times the phase-dependent
weight m0(t,x,u+w). Conditional on the incoming ordinary phase these
factors do not depend on the earlier history. Thus the older marks
have the ordinary incoming conditional law. The current independent
A coin contributes probability p, not one, at age zero and mark w0.
This is the ALL-physical-annular jump bridge, not the accepted-source
bridge. The pre/post and coin factors are essential.

Let kappa_rem^A be the actual past-age kernel of the increasing
remainder C-J, defined on its characteristic (1-theta)beta_src.
It has no zero-age atom: source ages equal zero only at actual
A births, and C-J has zero jump at every such physical event.
Additivity of the sampled path measures and PJP12 give

 kappa_src^A
   =theta[kappa_pre^A+p delta_(0,w0)]
                         +(1-theta)kappa_rem^A.       (JGI10)

This is an equality of finite conditional measures, with the usual
irrelevant choice of kappa_rem on {theta=1}. Taking Laplace transforms,

 g_h^src=theta a_h(pre)+m0/h
                         +(1-theta)b_h^rem,           (JGI11)

where b_h^rem is the actual clock-remainder conditional age tag.
On the sector theta=1 the exact identity is therefore

                         g_h^src=a_h(pre)+p/h         (JGI12)

for every h in the coherent version. This is precisely ARE's pointwise
annular scalar optimizer. The current theorems permit this sector;
JGI12 does not assert it has positive measure. Excluding it, controlling
the remainder bridge, or paying the corresponding small-scale reverse
dissipation requires additional mathematics.

Even though kappa_rem has no zero-age atom, it is not justified to
identify it with the source entrance kernel on its phase support.
Such an identification would require a clock/source trace statement
at possible continuous-phase jumps of the remainder. The present
result does not silently make theta an indicator or prove it is zero.
