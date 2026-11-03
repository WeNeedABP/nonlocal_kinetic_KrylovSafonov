# Actual jump energy pays the compensated full-row vertical profile work

Date: 3 November 2026. Author: `/root/copy_current`.
Status: auxiliary scalar threshold theorem; independent audit requested.

This extends the source-specific BVW calculation to RHF's entire
original stable row. The derivative of the full vertical flux need
not be a measure. The result is consequently a canonical compensated
distribution, defined by genuine mark truncations. It pays no
horizontal original-profile work and deletes no source or gauge face.

## FVW1. Actual law, energy and the retained threshold gauge

Use one physical position and one velocity, a finite actual time
interval J, and an actual positive law with X'=V. Write mu for its
departure occupation `dt Law(X_t,V_(t-))`; an actual alive restriction
is allowed. The predictable original row, retained as a departure
mark if it is history-dependent, satisfies

    lambda |w|^(-1-sigma)<=K(t,x,u,w)
                         <=Lambda |w|^(-1-sigma),
    K(t,x,u,w)=K(t,x,u,-w),              0<sigma<2.       (FVW1)

The receiving value below is the ORIGINAL profile at the actual
receiving physical velocity, including a postjump value that may
cause a genuine stop. Suppose the paid original-row energy is

    E_U=int mu(dt,dx,du) int_R
           |U(t,x,u+w)-U(t,x,u)|^2 K(t,x,u,w)dw<infinity. (FVW2)

GSC17 supplies E_U<=C Delta on its selected first-source law,
including its true stopped variants by predictable pre-alive
restriction. The positive extra-source energy is not needed for
(FVW2); it has already been paid separately there. For the original
martingale law its usual bracket supplies the corresponding energy.

Fix L>=1, a bounded physical spatial set A, and compact tests supported
in J times A times (-L,L). The actual local first-velocity occupation
from RHF2 gives

    M_A=int_(J x A x R) (1+|u|) dmu<infinity.            (FVW3)

It has a uniform bound on the actual one-forced-source families:
apply the bounded primitive product with the residual even row and
the one retained distinguished jump. There is no global first-moment
assumption and no velocity cutoff. Alive occupation only decreases
this positive quantity.

Use EXACTLY RHF's threshold gauge

    R_u=|u|+L,     s=r-u,
    W_L(r;u)=(1/2)int_R
       [(|w|-|s|)_+-(|w|-R_u)_+]K(t,x,u,w)dw.          (FVW4)

It is nonnegative and locally integrable for |r|<L. Its subtraction
is independent of r, but is not removed from the work calculation.

## FVW2. The weighted kernel calculation

For r!=u the threshold derivative is

    D_L(r;u)=-(1/2)sign(r-u)
                         int_(|w|>|r-u|) K(t,x,u,w)dw. (FVW5)

For sigma>=1 this pointwise function describes the derivative in
the principal-value sense; it is generally not locally integrable
in absolute value near r=u. We use it only in the compensated
formula below. It is not asserted to be a finite boundary measure.

For almost every r!=u, (FVW1) and RHF7 give

    |D_L(r;u)|<=C |r-u|^(-sigma),
    0<=W_L(r;u)<=C int_(|r-u|)^(R_u) z^(-sigma)dz.

They imply the uniform weighted bound

    int_(-L)^L [W_L(r;u)^2+|D_L(r;u)|^2]
                         /K(t,x,u,r-u) dr
       <=C_(L,lambda,Lambda,sigma)
                    [1+|u|^max(1-sigma,0)].            (FVW6)

Here and below the value at r=u can be omitted. For completeness,
the derivative-square quotient is at most C |r-u|^(1-sigma), whose
threshold singularity is integrable precisely in the required
range sigma<2. If |u|<=2L, then R_u<=3L. For the W-square quotient,
the cases sigma<1, sigma=1 and sigma>1 are respectively bounded by

    C_L |s|^(1+sigma),
    C_L |s|^2 [1+|log(|s|/(3L))|]^2,
    C_L |s|^(3-sigma),

on 0<|s|<=3L, after harmless enlargement of constants. These are
all integrable. If |u|>2L, then |s| is comparable to |u| and
0<=R_u-|s|<=2L. Thus W_L<=C L |s|^(-sigma), and both square
quotients are at most C_L |u|^(1-sigma). Integration over a strip
of length 2L proves (FVW6). The right side is bounded by C_L(1+|u|),
so its actual occupation integral is paid by (FVW3).

## FVW3. Literal truncated work and its exact compensation

Let K_eta=1_(|w|>eta)K, eta>0, and define W_L^eta and D_L^eta
by the same formulas with K_eta. For each eta, the derivative is
locally an integrable function, W_L^eta is continuous in r, and

    0<=W_L^eta<=W_L,       |D_L^eta|<=|D_L|.

Let Z_L^eta=mu W_L^eta dr, with u integrated out only after retaining
its original profile and row marks. For an ORIGINAL continuous U,
define its finite-cutoff vertical work by

    W_U^eta=div_r(U Z_L^eta e_r)-U partial_r Z_L^eta.   (FVW7)

Both products are legitimate at fixed eta on the compact physical
and threshold set. In particular U(t,x,r) is bounded there, even
if U at a departure velocity u is not globally bounded. For a test
phi with bounded phi and partial_r phi, integration by parts at
fixed departure gives

    <W_U^eta,phi>
      =-int mu(dt,dx,du) int_(-L)^L
          [U(t,x,r)-U(t,x,u)]
          [partial_r phi(t,x,r) W_L^eta(r;u)
                              +phi(t,x,r)D_L^eta(r;u)]dr. (FVW8)

The subtracted constant has zero contribution because
int partial_r(phi W_L^eta)dr=0 for an interior compact test.
No label approximation is used in this algebra. One may first
restrict the departure mark u to a bounded set to verify every
individual integral; the bound below removes that restriction.

Apply Cauchy--Schwarz to (FVW8) with the EXACT weight
K(t,x,u,r-u). Its first factor is at most sqrt(E_U), since the
receiver change r=u+w is an actual original-row jump difference.
The second factor is bounded by (FVW6) and (FVW3). Therefore

    |<W_U^eta,phi>|
      <=C_L sqrt(E_U M_A)
               [||partial_r phi||_infinity+||phi||_infinity]. (FVW9)

This bound is independent of eta. It uses no source-induced
compensator to replace the original energy and no receiving density
of the phase law.

## FVW4. Canonical full-row limit and its original-U scope

For r!=u, W_L^eta tends to W_L and D_L^eta tends to D_L as eta
tends to zero. The weighted-square domination (FVW6), integrated
against the actual occupation and (FVW3), gives convergence of the
coefficient in (FVW8) in L2(mu dr/K). Its pairing against the actual
jump difference therefore converges by (FVW2). This defines one
canonical full-row work distribution W_U, with

    <W_U,phi>=-int mu int_(-L)^L [U(t,x,r)-U(t,x,u)]
             [partial_r phi W_L+phi D_L]dr,             (FVW10)

and the same estimate (FVW9). In particular, on the selected GSC
family with fixed physical compact A and threshold L,

    |<W_U,phi>|<=C_(A,L) sqrt(Delta)
               [||partial_r phi||_infinity+||phi||_infinity]. (FVW11)

For a classical U, this distribution is the literal vertical work
`(partial_r U) Z_L`: at every fixed departure the locally integrable
W_L gives that identity by passing the finite-cutoff integration by
parts. For an original continuous MRP profile with the paid energy,
(FVW10) is the compensated limit just established. It is not an
arbitrary multiplication of U by the principal-value derivative,
and no finite Radon variation of W_U is asserted.
It is also not automatically the vertical part of an independently
defined intrinsic product with the FULL normal phase current; that
identification would require a compatible product/trace passage.

The proof is local only in the PHYSICAL spatial base and threshold;
all original departure velocities and all original jump sizes are
retained. A same-observation measurable base push preserves this
estimate when the physical base is retained as a mark and its
compact restriction is kept: the threshold derivative of the test
does not change. A regular forward chart is unnecessary for this
pure vertical component. Inverse-base identification is a separate
interface, as in BVW3.
In particular replacing U at the marked physical departure/receiver
base by U at a smoothed observation base is not included. At the
singular derivative D_L, bare continuity alone does not supply that
replacement or a new observation-base jump-energy estimate. Locally
continuous classical threshold derivatives permit the direct
literal-work comparison, but no such derivative is presumed for the
continuous MRP profile.

## FVW5. True faces and the remaining obligation

If the threshold test is chi(r)phi, the chi' W_L term is present
in (FVW10), paid by the corresponding test norm. Changing the RHF
subtraction convention changes W_L by an r-independent quantity;
its effect on ORIGINAL-U work is not silently discarded. All actual
extra-source and true post-death/time-face terms of the phase current
remain those of RHF, GSC and BSA. The present theorem bounds only
the stated original-row vertical component, with its fixed gauge.

BVW separately pays the finite ball source and its genuine boundary
trace at order epsilon. Together they show that these vertical
original-profile components are quantitatively small in the stated
threshold distribution norm. The complete original-profile work
still includes horizontal transport and its actual current trace.
No signed receiving gain, spatial-overlap lower bound, positive
parallel subcurrent or unrestricted regularity follows here.

Provenance: RHF2--4 supplies the exact full-tail threshold primitive,
local first-velocity occupation and current convention; GSC5 supplies
the actual ORIGINAL-row energy; BVW supplies the source-specific
threshold distribution formulation. Those complete arguments were
read for this derivation. The new interface is the explicit weighted
kernel calculation (FVW6) and its canonical energy-paid full-row
work limit, not a new assertion of phase density or generic current
renormalization.
