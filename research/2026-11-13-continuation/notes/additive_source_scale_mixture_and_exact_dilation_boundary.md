# An additive source scale mixture retains an exact dilation boundary

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: SMD. Version 1, frozen calculation; independent audit requested.
Status: exact observation/current bookkeeping and a calibration.
No communication theorem or target regularity is claimed.

## SMD1. Same law, immutable tag, and instantaneous additive priors

Use one actual kinetic law X'=V, an immutable binary I, and a
positive copy floor. In the native application this is NLA's
unchanged natural law with all tails and canonical drift retained.
Let Y be an independent even random vector with a smooth density
Gamma and finite first moment. For scale l>0 observe

    O_(l,tau)=X_(L-tau)+tau V_(L-tau)
                       +tau l Y+W_tau,                    (SMD1)

where W_tau is the same independent ballistic copy as in the
other native current formulas. Define

    B_l(tau)=E Var(I | O_(l,tau), observed birth data).       (SMD2)

All identities below can be applied fiberwise in the observed birth
coordinate and then integrated. The target being estimated in
SMD2 is the IMMUTABLE I. If a posterior of U at the receiving
velocity is used instead, its l-dependence is additional and must
not be silently omitted.

The receiving prior in SMD1 is exactly the instantaneous additive
source prior mu convolved in v by Gamma_l. For native small l,
SAC supplies genuine marked channels realizing this prior, with
uniform normalized counted harmonic fidelity. It does not replace
positive-age descendants by this prior.

Exact inputs:

- SAC v1 8cb7aba2f85ab5f2476d59afb802e22eeabde1df.
- NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9.
- CBA, research/2026-11-08-endpoint-communication/notes/
  commuting_velocity_source_copy_debit_and_log_age_balance.md,
  blob 433611e7f5e6f5e249fb05c0f00d851a6d5d6f1a.
- TBC f23d3bc7796fb18dc49b423d1a43ad40fd456cfc.

## SMD2. Exact fresh-velocity dilation

Differentiate SMD1 on the diagonal c=L-tau. Physical transport
contributes minus V dot grad of an observation test; differentiating
tau V contributes plus V dot grad, so those cancel. The fresh
independent velocity contributes

    E[l Y dot grad phi(O_(l,tau))].

It is NOT cancelled by physical transport, because physical
X'=V rather than V+lY. At fixed c and tau, differentiating the
source scale l gives E[tau Y dot grad phi]. Thus the fresh term
is exactly (l/tau) times the l-derivative of the copied prior.

The perspective chain rule for binary risk consequently gives

    d/dtau B_l(tau)
       =C_l(tau)+(l/tau) partial_l B_l(tau),               (SMD3)

where C_l contains the full physical velocity-generator current
and the independent-copy current, with their actual signs.
SMD3 imposes no bound on C_l. For bounded smooth tests it follows
directly from the kinetic generator. Positive observation floors,
relative density estimates, and the same truncation/localization
as in the native current notes justify the risk calculation.
Alternatively SMD3 is an exact decomposition of the fresh-noise
contribution once the other currents have been defined.

The sign can be checked without a generator: enlarging independent
Gaussian noise increases binary risk, so the fresh Gaussian
dilation is positive. It is not a free negative dissipation.

## SMD3. A fixed upper scale and moving lower scale

Let

    l_-(tau)=a tau^b,   b>0,
    l_+(tau)=l_0>l_-(tau),
    Z(tau)=log(l_0/l_-(tau)),
    M(tau)=int_(l_-(tau))^(l_0) B_l(tau) dl/l,
    F(tau)=M(tau)/Z(tau).                                (SMD4)

Here the scale is revealed in F: it is the mean of the conditional
risks, not the risk with an unrevealed mixture variable.
Leibniz' rule and SMD3 give the EXACT identity

    M'
      =int C_l dl/l
          +[B_(l_0)-(1+b)B_(l_-)]/tau,                   (SMD5)

and therefore

    F'
      =Z^(-1) int C_l dl/l
          +[B_(l_0)-(1+b)B_(l_-)+bF]/(tau Z).            (SMD6)

The positive upper-boundary term B_(l_0)/(tau Z) is required.
It comes from the fresh-velocity dilation, separately from the
moving lower boundary and the normalization derivative.

For the native candidate b=1/sigma, Z is asymptotic to
log(1/tau)/sigma. Thus the normalization coefficient
b/(tau Z) is asymptotic to 1/[tau log(1/tau)], independent
of sigma. Replacing it by a smaller coefficient through a
misidentification of Z would change the critical scale.

## SMD4. What a physical-current averaging gain would and would not give

Suppose, as an EXTRA input, one has a favorable estimate

    C_l <= C l^(-sigma) B_l.                             (SMD7)

This is not proved here. In particular the natural non-even drift
and full tail must be accounted for in any assertion of SMD7.
A shrinking-scale first-order bound can matter when sigma<1.

Without further information about l -> B_l, the valid crude bound is

    Z^(-1)int l^(-sigma)B_l dl/l
                         <= l_-^(-sigma) F.             (SMD8)

One cannot replace the right side by
l_-^(-sigma)F/Z merely by averaging the coefficient separately.

If the source dilation forms a Markov-ordered convolution family,
then B_l is nondecreasing in l. This holds, for example, for Gaussian
added noise. In that case the opposite-monotonicity integral
inequality DOES give

    Z^(-1)int l^(-sigma)B_l dl/l
       <= [Z^(-1)int l^(-sigma)dl/l] F
       <= l_-^(-sigma)F/(sigma Z).                       (SMD9)

For clarity, this follows by integrating
(l^(-sigma)-r^(-sigma))(B_l-B_r)<=0 over the square of scale
parameters with measure dl/l dr/r. A generic smooth even density
has not been assumed to possess this scale ordering.

Even if SMD7 and SMD9 both hold, setting b=1/sigma only makes the
physical coefficient C a^(-sigma)/(tau Z). It leaves SMD6's
upper dilation boundary. Thus obtaining a small physical coefficient
by choosing a large does not eliminate the complete current debit.

## SMD5. An exact static calibration of the upper boundary

This subsection is an observation calibration, outside the native
full-stable class. Let I be balanced, X=x_I with distinct fixed
anchors, V=0, and omit W_tau. For an independent Y with a positive
smooth density and a positive finite moment, put

    b_0(delta)=Risk(I | x_I+delta Y).

Then

    B_l(tau)=b_0(tau l),   C_l=0.                         (SMD10)

The physical label is perfectly known from X. A nearest-anchor
classifier shows b_0(delta)<=C delta^p for small delta whenever
E|Y|^p<infinity. Consequently

    int_0^infinity b_0(exp(-z))dz < infinity.             (SMD11)

Put z=log(1/tau). For the fixed upper scale in SMD4,

    M(z)=int_(z-log l_0)^((1+b)z-log a)
                                      b_0(exp(-u))du,    (SMD12)
    dM/dz=(1+b)b_0(a exp(-(1+b)z))
                             -b_0(l_0 exp(-z)).           (SMD13)

This realizes SMD5 with equality, including the upper debit.
The finite integrated fine risk SMD11 is fully compatible with
M(z) decreasing to zero. The decrease is exactly supplied by that
upper boundary. Hence that boundary cannot be discarded on the
ground that the fine risk is integrable.

This is not a target counterexample and not an actual native
source-descendant family. Its purpose is to verify the sign and
show why the existing fine-risk budget alone does not pay the
missing boundary in a contradiction argument.

## SMD6. A moving upper scale cancels the boundary but changes the fine face

For general differentiable endpoints l_-(tau),l_+(tau), the exact
unnormalized identity is

    M'=int C_l dl/l
       +(1/tau+l_+'/l_+)B_(l_+)
       -(1/tau+l_-'/l_-)B_(l_-).                         (SMD14)

Taking l_+(tau)=R/tau cancels the upper boundary. But now the
added spatial-noise scales tau l range up to a FIXED macroscopic R.

The same static calibration proves a sharp obstruction to carrying
over the old integrated fine budget. With l_-=a tau^b,

    M(tau)=int_(a tau^(1+b))^R b_0(delta)d delta/delta
                -> M_infinity in (0,infinity),           (SMD15)

because b_0 is strictly positive on every compact interval of
positive scales, and SMD11 controls its small-scale tail. Meanwhile,

    Z(tau)=log(R/[a tau^(1+b)]).

Thus

    F(tau) ~ M_infinity/[(1+b)log(1/tau)],                (SMD16)

and its integral in z=log(1/tau) diverges logarithmically.
This happens even though the physical bit error is zero and the
unmixed fine risk satisfies SMD11. The growing velocity scales
have changed the observation/fine-face problem.

## SMD7. Remaining actual-age gate

For genuine recent populations, one must additionally retain the
birth/current mismatch and the full physical harmonic square.
SAC gives same-U fidelity uniformly in the channel scale and
source age; it does not propagate birth posterior scores to an
age comparable to l^sigma. The actual source reaction therefore
cannot be replaced by SMD3 or by a free-flight dilation.

A possible positive result must pay the complete finite-age
source/current expression, or supply a new trace estimate. SMD
parks only the incomplete log-scale argument that averages a
physical coefficient while omitting fresh-velocity dilation or
silently retaining an obsolete fine budget.
