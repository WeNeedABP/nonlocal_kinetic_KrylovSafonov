# RCH35 — Reference density turns the envelope gap into a receiver-height budget

20 November 2026. Author: `/root`. **Written auxiliary theorem; independent
review requested.** This is a consequence of the new deficit-dependent
envelope estimate on its own reference/contact experiment. It does not give
an occupation density for the original rough row or for the contact law.

## 1. Inputs and exact scope

Use ECR35 v2 (`envelope_nonsmooth_contact_kinetic_comparison.md`, blob
`932eab201fe6a245074b3dbfcb6f5496917ce173`) and DCP35 v2
(`envelope_deficit_dependent_curvature_and_propagation.md`, blob
`271ca78869e7893ef6941388e94f48e041c06dee`). Their original-contact equation,
legal-contact margin, full true receiving values, finite classical calculus,
and genuine stopping/exit conventions remain hypotheses. The regular
majorant obstacle introduced in ECR35 is allowed; its receiving gap is still
measured against the ORIGINAL field.

Write the small parameter as epsilon, to distinguish it from any proposed
Holder exponent. Let F_epsilon>=0 be a full original height and

    f_epsilon=exp(-epsilon F_epsilon/2),
    U_epsilon=q_epsilon-conv(q_epsilon-f_tilde_epsilon),
    H_epsilon=1-U_epsilon,
    Q_epsilon(t)=epsilon c Qbar(t),       c>0 fixed.             (R1)

Here Qbar is fixed positive definite, transported by the relevant kinetic
drift, and uniformly positive and bounded on the declared time interval.
The upper comparison source for f is at most epsilon A0. For original
heights with (Y+L_k)F<=Astar, reverse time as in ACH34: the forward
subsolution has source at most epsilon Astar/2, with its favorable
exponential remainder retained. Every source contact is legal before using
this bound. No original-law occupation estimate is assumed for the new law.

Start the constant-row BACKWARD reference at a fixed phase z0 and calendar
time t0. Suppose H_epsilon(t0,z0)<=epsilon C0. Stop at the true exit from a
fixed bounded sender domain Omega, also before the lower time boundary.
The legal-contact domain may grow as epsilon decreases; the SENDER stopping
domain Omega and the reference law do not change with epsilon. The
classical stage is chosen after epsilon and the required contact radius.

DCP35 then gives, uniformly for 0<=r<=T,

    E H_epsilon(R_(r wedge tau))
      +E int_0^(r wedge tau) D_epsilon(R_u)du
        <=epsilon C_*,                                      (R2)

where C_* depends on C0,A0,c,Qbar,T,d,sigma,lambda,Lambda and the declared
geometry, not on epsilon or the classical approximation index. For example
one may take the DCP expression with

    C_* <= C_sigma [C0+A0 T
                  +(Lambda-lambda)^(2/sigma)c
                    (int_0^T ||Qbar_vv||^(sigma/2)du)^(2/sigma)].

The stopped terminal value in R2 is the genuine H, including jump exits.
For a time band 0<r0<r1<=T and a compact phase set K, assume the killed
reference density has a uniform positive lower bound on a fixed
neighborhood K_plus of K:

    P(R_r in d(t0-r,z), r<tau) >= c_K dz,
    z in K_plus,       r0<=r<=r1.                            (R3)

Section 4 proves that a bounded Omega can be chosen to ensure R3 for any
fixed compact K_plus and positive time band. This is a CONSTANT-row fact.

## 2. A pointwise envelope-deficit estimate

The exact geometric fact needed is

    H_epsilon(t,z)+q_epsilon(t,z)=1+Gamma_epsilon(t,z),

which is convex in the entire phase variable. Thus for any Euclidean phase
ball B_delta whose translate about z lies in K_plus, Jensen gives

    H_epsilon(t,z)
      <= average_(h in B_delta) H_epsilon(t,z+h)
          +(1/2)average_(h in B_delta) h^T Q_epsilon(t)h.      (R4)

This is an upper bound from SEMICONVEXITY of H. It is not an unsupported
gradient bound near a maximum of U. The linear cross term of q averages to
zero. By R2-R3,

    int_(K_plus) H_epsilon(t0-r,z)dz <=epsilon C_*/c_K.

Choose a fixed delta>0 for the compact inclusion K inside K_plus and use
||Q_epsilon||<=epsilon c C_Q. R4 proves

    sup_(r0<=r<=r1, z in K) H_epsilon(t0-r,z)
        <=epsilon C_(K,r0,r1,Omega,c).                       (R5)

If the original finite-stage inequalities are only stated for a.e. time,
R5 first holds at those times and extends to the live sender region using
the local time continuity proved in ECR35. The estimate concerns the
regularized majorant U, not the original f. Its constants may be very large
when r0 decreases or K requires ballistic travel; no uniformity in those
changes is claimed.

## 3. A full velocity-receiver height budget on the SAME contact law

Fix compact contact phases Kc and a receiver velocity ball B_R. Choose K in
R5 to contain every (x,v') with (x,v) in Kc and v' in B_R, together with a
small phase margin. Let

    pi_epsilon(dr,dz,dz')
       =1_(r<tau) Law(Z_r)(dz) kappa_(t0-r,z)(dz') dr          (R6)

be the actual reference-to-active-contact coupling. It has the same
calendar time on both sides. Retain only contacts z'=(x',v') in Kc when
stating the following local estimate; no deleted mass is silently paid.

Assume the literal field satisfies

    f_epsilon(t,x',v'')>=c_F>0
    for r0<=t0-t<=r1, x' in projection_x Kc, v'' in B_R,       (R7)

with c_F independent of epsilon and the classical stage. This is needed to
convert exponential loss into the ORIGINAL height. It is not implied by
small squared exponential jump energy alone.

At a selected original contact a=(x',v'), define its complete receiving gap

    D_a=int [U_epsilon(t,x',v'+w)-f_epsilon(t,x',v'+w)]
                                              k(t,a,w)nu(dw).

Because v' stays in a fixed compact and v'' stays in B_R, the lower kernel
bound yields

    int_(B_R) (U_epsilon-f_epsilon)(t,x',v'')dv'' <=C_R D_a.  (R8)

At w=0 the stable density is singular; its lower bound on this bounded
receiving range is still valid and the singleton has zero Lebesgue measure.
All of D_a is retained before taking the harmless restricted lower bound.
Use 1-f=(1-U)+(U-f), R5 and R8:

    int_(B_R) [1-f_epsilon(t,x',v'')]dv''
                  <=C_R epsilon+C_R D_a.                    (R9)

On R7, -log r<=c_F^(-1)(1-r). Integrating R9 against the selected contact
coupling, summing its positive weights, and using the SAME gap budget R2
therefore proves

    int_(r0)^(r1) E[1_(r<tau) sum_i theta_i 1_(z_i in Kc)
                     int_(B_R) F_epsilon(t0-r,x_i,v'')dv'']dr
                         <= C_(Kc,R,r0,r1,Omega,c,c_F).      (R10)

The source in this statement is the selected-contact spatial occupation;
the receiving velocity variable is honest Lebesgue measure at that SAME
position and time. This is stronger than alpha F_receiver small from a
squared exponential increment: the normalized ORIGINAL height is bounded
on this particular positive receiver carrier. It does not reassign this
resource to an original-prefix law, another optimizer, or arbitrary times.

The same argument converts R2's contact loss into a local own-height
occupation bound, using R7 on Kc itself. DCP's coupling also retains

    E_live sum_i theta_i |z_i-Z_r|^2 <= C_*/(c qbar_*),        (R11)

where Qbar>=qbar_* I. The more precise time powers and anisotropic versions
are DCP D13-D17. Neither R10 nor R11 is a density lower bound for the contact
position marginal. A martingale coupling can send a smooth measure to an
atomic measure; this geometric limitation has not disappeared.

### Native application and its limit order

Literal ZBU32 (`research/2026-11-19-morning-continuation/notes/
native_zero_birth_union_source_budget.md`, blob
`13364903477669cc33c67f721b252a011b191c57`) supplies nonnegative classical
h_i,j, bounded original upper source A_j, and own-anchor height
<=2delta_j/alpha. Take epsilon=alpha and F=h_i,j WITHOUT importing another
law's coercive P resource. On every fixed receiving compact, ZBU2/6 and the
classical approximation give alpha h_i,j<=C uniformly for small alpha and
large j, so R7 holds. The contact-legality radius for Q=alpha c Qbar grows
like alpha^(-1/2); at fixed alpha, choose j after that radius so all contacts
lie inside the original source-valid box. The source error
(h_j+C M_j R_j^(-sigma))/alpha tends to zero in this allowed order.

At a raw own anchor the initial deficit is o_j(1) at fixed alpha. A
right-time entrance and the approximation errors must be kept until that
limit; R2 may equally be applied with an explicit epsilon C0 entrance
allowance. This note does not claim an exact zero entrance at a finite
classical stage.

## 4. Direct constant-reference killed-density lemma

Here is an elementary proof of the only density lower bound used above.
For the constant symmetric stable velocity driver, split the Poisson random
measure at a small radius eta. The compensated part with |w|<=eta is a
square-integrable martingale, with expected quadratic variation at most
C T eta^(2-sigma). By the L2 maximal inequality, eta can be chosen so that
the event its entire velocity path has supremum <=delta has probability
at least 1/2. Its position contribution then has supremum <=T delta. This
part is independent of the finite-rate |w|>eta process.

Fix r in [r0,r1]. Declare four disjoint small time windows, centered at four
fixed fractions of r, with mutual separations at least c r. Require exactly
one large jump in each and no other large jump before r. The Poisson time
density for this event is positive and uniformly bounded below on the
chosen windows, because r lies in a fixed compact positive interval.

Fix the first two marks in small balls around M e and -M e for one unit
vector e, with M to be chosen. For fixed jump times and these first marks,
the map from the last two marks (w3,w4) to the final (X_r,V_r) is affine,
with linear blocks

    (w3,w4) -> (-(r-s3)w3-(r-s4)w4, w3+w4).

Its determinant has absolute value |s4-s3|^d, bounded above and away from
zero on the declared time windows. For every target in fixed K_plus and
every retained small-jump path, the uniquely required w3,w4 stay in a fixed
bounded set. Taking M sufficiently large ensures they are also bounded
away from zero uniformly: the displacement created by the first opposite
marks is of size M(s2-s1), and solving with s4-s3 bounded below makes the
leading last two marks opposite nonzero fixed multiples of M. Shrink the
time/first-mark windows if necessary; bounded target/noise perturbations
then cannot cancel those leading terms.

The stable mark density is bounded below on all four resulting compact mark
sets. Changing variables in (w3,w4), integrating the first two marks and
the four time windows, then averaging the independent small-jump event
proves a positive endpoint density lower bound uniform on K_plus and
r in [r0,r1]. Every selected path has uniformly bounded velocity and
position, since all four marks and the small residual path are bounded.
Choose a bounded sender domain Omega containing those paths with a positive
margin. They all survive its true killing, so the same density lower bound
holds for the killed reference. This proves R3 without a regularity theorem
for any variable original row or a statement about its adjoint.

## 5. Remaining obligation

R10 supplies precisely a same-time, full-velocity receiver resource for the
new contact experiment. To close the target one still needs an admissible
dynamic/transport comparison or a quantitative contact-image estimate
turning the two complementary contact-position occupations into a common
positive receiving component. Neither smoothness of the reference nor
Wasserstein closeness alone proves that assertion. This is the next test.
