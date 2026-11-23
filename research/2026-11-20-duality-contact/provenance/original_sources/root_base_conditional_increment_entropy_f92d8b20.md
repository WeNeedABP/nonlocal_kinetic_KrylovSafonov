# The centered bridge current costs history entropy conditional on the observed base

Date: 2026-10-30. Author: `/root`.
Status: complete auxiliary refinement of ICE/WIC; independent audit
requested. This subtracts information already visible in the observed
position. It does not bound the remaining physical-lag integral.

Inputs: `clock_centered_increment_entropy_current.md` (ICE),
`clock_terminal_weighted_increment_current.md` (WIC), and the exact
endpoint-weighted Stein bridge. All incoming histories below belong
to ONE actual bridge; no fresh priors are substituted across times.

## BCI1. Fixed position observation and Gaussian conditioning

Use WIC's incoming-history probability pi(dj), incoming point
z_j=(x_j,v_j), old weight alpha_j>0 and recent endpoint mean beta_j>=0.
The old bridge posterior is constant alpha_j. The recent posterior is
h_(j,u), with integral p_(j,u)h_(j,u)=beta_j. The current increment
Y enters only velocity. Observe

    (x_j,v_j+Y)+G_S,
    S = [ E  B ; B^T  C ] >0,
    D=C-B^T E^(-1)B >0.                                 (BCI1)

At observed position a, conditional on j, the remaining velocity
observation is

    v_j+B^T E^(-1)(a-x_j)+Y+G_D.                         (BCI2)

In particular the position observation has density gamma_E(a-x_j)
INDEPENDENT of Y. Its multiplication of the incoming-history law
therefore leaves the centered bounded-Gaussian increment law unchanged.
The mean shift in BCI2 is just another incoming velocity shift and
does not change any ICE/WIC constant.

For precision, put

    p_X(a)=integral gamma_E(a-x_j)pi(dj),
    pi_a(dj)=gamma_E(a-x_j)pi(dj)/p_X(a).

The strictly positive Gaussian gives p_X(a)>0. The old and recent
position marginals are

    m_X(a)=integral alpha_j gamma_E(a-x_j)pi(dj),
    n_X(a)=integral beta_j gamma_E(a-x_j)pi(dj).           (BCI3)

They have total masses M and N. If N=0 all recent quantities vanish.
The finite-mass, bounded-ratio assumptions of WIC make all relative
entropies below finite in the intended application.

## BCI2. The exact conditional history entropy

Define the canonical position entropy

    H_X=integral n_X log(n_X/m_X)da-N log(N/M).

Let H_pre be WIC's canonical history entropy. Applying the entropy
chain rule to the history-to-position observation gives

    H_pre|X := H_pre-H_X >=0.                            (BCI4)

More explicitly, if M_a=integral alpha_j dpi_a and
N_a=integral beta_j dpi_a, then

    H_pre|X
      =integral p_X(a) [integral beta_j log(beta_j/alpha_j)dpi_a
                                      -N_a log(N_a/M_a)]da. (BCI5)

This is nonnegative by Jensen in EACH position fiber. It is not an
infinity-minus-infinity definition; the displayed conditional integral
also defines the quantity whenever such an extended formulation is
needed. WIC's within-history entropy I_u has the corresponding fiber
decomposition, whose integral is EXACTLY I_u, because gamma_E integrates
to one and its factor does not depend on Y.

## BCI3. Fiberwise current bound

Apply WIC7 within each probability mixture pi_a using the observation
BCI2, then multiply by p_X(a) and integrate a. The velocity Schur
leverage is the same in every fiber:

    ell=||D^(-1)||=||L_0^T S^(-1)L_0||,
    L_0=(0,I)^T.

The current difference K_D and the observed recent density n therefore
satisfy the sharper inequality

    integral |K_D|^2/n
      <= C q u min(1,q u ell)[H_pre-H_X+N]
                                             +C q u I_u. (BCI6)

Indeed the full density and current in each fiber equal p_X(a) times
their conditional versions, so the quadratic perspective has exactly
one factor p_X(a), not its square. All conditional mass-normalization
terms are retained in BCI5. For predictable weights, I_u=0 and BCI6
is the corresponding refinement of ICE8.

The subtraction is substantive: information distinguishing histories
solely through their observed position does not have to be charged
again as a velocity increment error. No conditional sub-Gaussian
estimate after observing the FULL phase point is asserted. That stronger
conditioning would involve an arbitrary incoming posterior and does not
follow from the same argument.

## BCI4. The entropy edge is already conditional on this base

For the actual fraction family

    S(u)=S_*+theta q(1-u)L_0 L_0^T,

the blocks E and B are constant in u. The position marginals BCI3 are
also constant, since the recent posterior mass beta_j is constant.
Thus H_X is constant throughout this bridge. If H(u) is WIC's full
canonical observed entropy, define

    H_v|X(u)=H(u)-H_X >=0.                              (BCI7)

This is the recent-vs-old relative entropy of the observed conditional
velocity laws, averaged with the recent position mass. In particular

    H'(u)=(H_v|X)'(u),
    H(1)-H(0)=H_v|X(1)-H_v|X(0).                        (BCI8)

The exact WIC weighted flux and its extra half-current are unchanged.
Using BCI6 in the same Young calculation gives

    (theta q/4)integral_0^1 F_v(u)du
       <=H_v|X(1)-H_v|X(0)
           +(C/theta)W_theta(q ell_*)[H_pre-H_X+N]
           +C(1+kappa^(-1))I_1/theta.                  (BCI9)

Both endpoints still belong to this SAME bridge and observation family.
The positive anti-heat Fisher sign is unchanged. The I_1 terms retain
the DTE global or NAC/FEB localized payment already proved separately.

## BCI5. Remaining chronology problem

The observed base entropy H_X depends on the physical bridge time,
incoming law, and future covariance, even though it is constant during
one fraction interval. Summing BCI9 across actual bridges therefore
requires the exact changes of those base marginals and covariances.
It does not permit cancellation of independent H_X values belonging
to different times or insertion of a frozen prior.

Moreover H_pre-H_X can remain positive at arbitrarily small physical
lag. A bridge may start with information about the recent cohort in
its velocity or its latent history which is not determined by the
observed position. No vanishing rate for that conditional information
has been established. Removing a finite birth channel leaves the
critical small-q clock asymptotics, so directly summing BCI9 can still
diverge like the integral of inverse lag.

The result supplies the correct conditional-information quantity for
a signed chronological identity. It does not by itself bound DLG's
ordered physical current or remove the terminal spatial trace.
