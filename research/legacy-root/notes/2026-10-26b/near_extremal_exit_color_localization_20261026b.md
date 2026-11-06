# Near-extremal localization by resetting only the exited color

Date: 2026-10-26. Author: /root.
Status: probabilistic and Gaussian boundary estimates proved below; integration
into the complete full-clock entropy chain rule is under separate review.
No bound for the retained signed passive current or target Holder theorem is
claimed.

This note addresses the ACTUAL local exit obligation. It does not assert
small exit probability is paid by the solution energy. Instead, reset the
exited COLOR to its initial near-extremal label, continue the phase with
admissible noise, and pay the color change by its original stopped deficit.
The unsmoothed Gaussian entropy loses at most the exit probability, which
has a separate structural short-time bound.

## NCL1. Original stopped inputs and exact scope

Use an existing SCI original approximating law on a strict comparison core
O compactly contained in the target's classical region in t,x,v. Let rho be
its actual geometric exit time, possibly greater than T, and tau=rho wedge T
its stopped integration horizon. Before rho it has the original increment-even kernel, including the full
stable baseline; its individual consistency error is included in e below.
The kernel can be continued after rho by fresh additive stable noise with
the same ellipticity bounds. The continued phase is denoted Z_r=(Y_r,V_r),
with Y'=V after the usual sign change from the literal backward transport.
The alive flag is retained as a hidden state. No rough process limit is used.

Let I be either0 or1, let 0<=f<=1 on the full velocity strip, and set
F_r=f(t_star-r,-Y_r,V_r) on the original path through its actual exit,
retaining its true velocity overshoot value. Assume the original stopped
Dynkin interface from SCI:
the drift of F has absolute value at most e, and its jump bracket is
Gamma_K(f)dr before tau. The source essential norm is justified by that
original interface, not by evaluating an arbitrary null-set representative.

Write D_r=|I-F_r|, epsilon_I=E D_0, and delta=epsilon_I+Te.
Stopped first- and second-moment identities give

    E D_(r wedge tau)<=delta,       0<=r<=T,
    E D_tau<=delta,
    E int_0^tau Gamma_K(f)dr<=C delta.                    (NCL1.1)

For completeness D is F if I=0 and1-F if I=1. Its drift has the same
absolute bound and its square bracket is Gamma_K(f). Since D²<=D,

    E int_0^tau Gamma_K(f)dr
       =E D_tau²-E D_0²-2E int_0^tau D_r drift(D)_r dr
       <=epsilon_I+3Te<=3delta.

The stopped integration includes a geometric exit's triggering jump; capping
at T does NOT itself mark the path dead. Additional source stops can be
included in the budget estimates, but their probability must then be kept
separately in the trace bound and has no automatic C*T estimate. For a mixture
of the two initial labels, condition on I and average.

## NCL2. Continue the phase, reset the color once

Define on the CONTINUED phase law

    b_r = F_r for r<rho,        b_r=I for r>=rho, 0<=r<=T.         (NCL2.1)

Before rho the original path and color are unchanged. At rho, if rho<=T,
the color is reset; thereafter the label is constant while the phase keeps moving.
It need not be a deterministic function of the current phase. This is
why the alive flag and I remain hidden variables in Gaussian observations.

Its distance from the initial label obeys

    E|b_r-I|<=delta,       E|b_r-I|²<=delta.               (NCL2.2)

Compared with the original stopped color F_(r wedge tau), the correction
is exactly (I-F_rho)1_(rho<=r). On [0,T] its total variation is
1_(rho<=T)|I-F_rho|<=D_tau, whose expectation is at most delta. This correction is adapted
finite variation; at a jump exit it need not be predictable. It must NOT
be silently treated as a continuous source or added a second time to
the actual endpoint jump.

The extra stochastic phase after geometric exit is constructed independently of
the past. Its kernel remains even and stable-comparable. On re-entry
the hidden dead flag remains dead; the color does not revert to f.

## NCL3. Full current-color jump energy remains paid

At an alive prestate, distinguish jumps whose endpoint is inside the core
from jumps which trigger its exit. The actual endpoint color is f_post for
the first kind and I for the second. Thus

    Gamma_b
      =int_(stay) |f_post-f_pre|² K
         +int_(exit) |I-f_pre|² K
      <=2 Gamma_K(f)+2 int_(exit) |I-f_post|² K.           (NCL3.1)

After rho every current-color increment is zero. Original exit compensation
gives

    E int_0^tau dr int_(exit) |I-f_post|² K
       =E[1_(tau is a jump exit)|I-F_tau|²]
       <=delta.                                         (NCL3.2)

This is a single original exit, with its actual overshoot; no receiving
law or different source measure appears. Therefore

    E int_0^T Gamma_b dr<=C delta.                        (NCL3.3)

Every NONJUMP geometric exit can create an additional color jump of squared
size |I-F_rho|², with expected size at most delta on {rho<=T}. This includes
continuous spatial exits and possible continuous velocity-boundary hitting
by an infinite-activity path. It is a separate finite-variation color seam,
not a Levy jump of the phase. A fixed terminal integration horizon is not
an exit/reset; if another time stop is imposed, its seam must be accounted
for separately.

Exact directional Gaussian disintegration gives the same energy for the
actual frozen jump endpoints:
int m(dtheta)nu(dq)E|b_post-b_pre|²=Gamma_b.
Consequently the HCF/DCF, SLC, and coefficient-one defect-freezing estimates
apply to these true terminal colors on the SAME continued phase/prior:
their costs are C sqrt(H T delta)+C H delta. They require bounded colors,
same-state coupling, and the energy identity, not a deterministic global
color function.

## NCL4. A smooth extension isolates the integrable exit source

Choose a fixed smooth cutoff chi equal to1 on a neighborhood of the core
and supported in a slightly larger strict classical comparison region.
For each initial branch define the global bounded classical extension

    F^I(r,z)=I+chi(r,z)[f(t_star-r,-y,v)-I].               (NCL4.1)

Outside the support it is the constant I. All its derivatives needed in
DFB/UCF are individually bounded, because the cutoff support is compact
inside the classical region. These bounds are NOT claimed structural.

At a prestate in the core, chi and its relevant derivatives equal1 and0,
respectively. Thus the only difference between its velocity generator
and the original color generator is

    L_K F^I-L_K f
       =int (1-chi_post)(I-f_post)K.                     (NCL4.2)

The integrand has one fixed sign, since I is0 or1 and0<=f<=1. Its support
is outside the core and hence corresponds to an original exit jump.
Original exit compensation therefore yields

    E int_0^tau |L_K F^I-L_K f| dr
       <=E[1_(jump exit)|I-F_tau|]<=delta.               (NCL4.3)

There is no derivative of K and no uniform bound on an exit density.
The cutoff equals1 on a neighborhood, so this discrepancy is also
separated from the singular small increments at each core prestate.

Alternatively the actual stopped endpoint color b gives an effective
first-order jump seam

    J_b=J_f+E[1_(exit)(I-f_post)].

Its full clock integral cancels the original continuous -L_K f drift,
leaving the signed exit source in NCL4.2 with chi replaced by the exit
indicator. Its expected absolute integral is likewise at most delta.
This accounts for a jump exit inside the true current endpoint, rather
than paying it twice as an extra entropy jump.

For current marks freeze the PRE-JUMP alive/dead branch in the smooth
reference: evaluate F^I at every endpoint of an ALIVE prestate, and evaluate
the constant I at every endpoint of a DEAD prestate. The actual endpoint
color, in contrast, updates the flag when that physical jump exits. The smooth
extension supplies the L1 Gaussian density estimates on the alive part;
the dead color has zero color derivatives even after spatial re-entry.
At an alive current mark, the difference between the actual post-jump
color and this reference is supported on a jump exit, with integrated
L1 cost at most E|I-F^I_tau|<=delta. After a dead mark both colors remain I;
one must not compare the dead color with F^I at a re-entered phase point.
All nonjump exit resets remain separate finite-variation color seams. A complete
stopped UCF derivation must use these facts explicitly; it is not
established merely by declaring the stopped color globally classical.

## NCL5. Gaussian entropy cost of color seams

For a fixed state law and any coupled bounded colors b,c in[0,1], with
the SAME independent Gaussian observation O, conditional Jensen gives

    |R(b)-R(c)|
      =|E[(E[b|O])²-(E[c|O])²]|
      <=2E|b-c|.                                        (NCL5.1)

This remains true with the copied covariance revealed, because it is
independent of the state/colors. A finite-variation color change of
expected total variation delta therefore contributes at most2delta
at each covariance, or2H log(a1/a0)delta after h and amplitude integration.

For a jump arriving as an infinitesimal mixture, the first variation
changes by 2int m delta_q, again bounded by2E|delta_b|. Thus the same
L1 estimate pays the exit correction in either the finite endpoint
decomposition or the unconditional first-variation derivation, provided
one uses ONE accounting convention consistently.

## NCL6. The h=0 trace loses only the structural exit probability

Let P_r be the unconditional continued phase law and define
R_0(r)=E[(E[b_r|Z_r])²]. For any deterministic Borel g_r(z) in[0,1]
which equals the original f on the alive core,

    E b_r²-R_0(r)
       =E Var(b_r|Z_r)
       <=E|b_r-g_r(Z_r)|²
       <=P(rho<=r).                                     (NCL6.1)

The first equality is conditional variance; the inequality uses optimality
of the conditional mean. The test g equals b on every alive path. On dead
paths both are bounded in[0,1], including possible re-entry into the core.

For any positive copied covariance C_h tending to zero in probability,
independently of the latent state and color,

    lim_(h down to0) E_copy R(P_r,b_r;a C_h)=R_0(r),       (NCL6.2)

uniformly for a on a fixed compact positive interval in the dominated
convergence sense. Data processing gives the upper bound R<=R_0.
For the reverse limit use the variational expression
R=sup_phi[2E b phi(Z+G)-E phi(Z+G)²], approximate E[b|Z] in L2(P)
by bounded continuous phi, and use G->0 in probability. Boundedness
permits averaging over the copy and a. The single-h covariance law
suffices; no false pathwise scaling identity is used.

By NCL2, E b_r² differs from E I by at most2delta. Thus

    lim_(h down to0) E_copy R(P_r,b_r;a C_h)
          >=E I-2delta-P(rho<=r).                        (NCL6.3)

For source starts in a fixed smaller compact, with no additional early source
stop, and a short structural horizon T, original stable maximal bounds make P(rho<=T)<=C T after
fixing an admitted velocity margin; position exit is excluded on the
corresponding small-velocity event. This probability is controlled
separately from delta. It can be made a small structural constant by
choosing T, but it is NOT asserted O(delta).

## Exact contribution and remaining work

The original near-extremal deficit pays (i) reset color variation,
(ii) every original endpoint color energy including exit-triggering
jumps, and (iii) the smooth-extension tail source. The loss at the
unsmoothed observation edge is explicitly bounded by the independent
short-time exit probability. No cemetery label revelation with a hidden
order-one information cost is inserted.

A complete application still needs the rigorous full-clock entropy
chain rule for the hidden alive/dead color with its nonjump exit
seam, plus an estimate of the retained signed current on the actual
evolving priors. The frozen arbitrary-prior estimates have substantial
obstructions. This localization note supplies neither that estimate nor
the final spatial/Hölder bridge.
