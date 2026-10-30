# Independent audit: base-conditional centered increment entropy

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Source: `root_base_conditional_increment_entropy.md`, frozen Git blob
`f92d8b20a945a33c87ddd6bd81293af7c472a5c7`.
Status: **NO GAP FOUND in BCI1--9 or the stated single-bridge scope.**

## BCIA1. Gaussian position fibers preserve the increment prior

With S=[E,B;B^T,C]>0, condition the independent Gaussian observation on
its position value a. At fixed incoming history j this fixes the
Gaussian position noise to a-x_j, and the velocity noise becomes

    B^T E^(-1)(a-x_j)+G_D,
    D=C-B^T E^(-1)B.

The current increment Y affects only velocity and is independent of
the Gaussian observation. Therefore the factor gamma_E(a-x_j) does
not tilt its prior. The centered bounded-Gaussian increment density,
its Q_j/q bounds, and its endpoint posterior function h_(j,u) are
unchanged. Only the history probability and incoming velocity shift
change. The positive position density p_X makes pi_a a legitimate
probability kernel for every a, up to ordinary Borel versions.

The resulting history-dependent velocity shift has no effect on any
ICE/WIC constant. Their inequalities are invariant under such observed
translations. The Schur identity gives

    L_0^T S^(-1)L_0=D^(-1),

so the fiber leverage is exactly the claimed full phase leverage.

## BCIA2. Entropy chain rule with every mass retained

Write M_a=integral alpha_j dpi_a and N_a=integral beta_j dpi_a. Then
m_X=p_X M_a and n_X=p_X N_a. The global canonical constants
-N log(N/M) cancel in H_pre-H_X, leaving

    integral p_X(a) [integral beta_j log(beta_j/alpha_j)dpi_a
                        -N_a log(N_a/M_a)]da.

Each bracket is a nonnegative unnormalized canonical relative entropy.
This verifies the precise conditional-history quantity and its mass
normalizations. The displayed nonnegative fiber integral also supplies
an extended definition without subtracting two infinities. The intended
bounded-ratio terminal application has finite entropies.

For I_u, integrate the fiber expression against p_X. Because
p_X pi_a=gamma_E(a-x_j)pi and gamma_E integrates to one, the result is
exactly the original I_u. No inequality or extra normalization is lost.

## BCIA3. Perspective scaling of the current

At position a the full phase density is p_X(a) times its conditional
velocity density, and the current has the same single factor p_X.
The recent-to-old ratio is unchanged by this factor. Consequently

    |K_D|^2/n=p_X(a)|K_D,fiber|^2/n_fiber.

Apply WIC7 to each fiber and integrate. The history cost becomes the
preceding conditional-history integral; the within-history cost is I_u;
and integral p_X N_a=N. This proves exactly

    integral |K_D|^2/n
      <=C q u min(1,q u ell)(H_pre-H_X+N)+C q u I_u.

The argument only conditions first on the observed position, whose
noise is independent of Y. It does not claim arbitrary posterior
concentration of the incoming history after observing the full phase
point. That stronger property can fail and is unnecessary here.

## BCIA4. The same bridge has a conditional-velocity entropy edge

For S(u)=S_*+theta q(1-u)L_0L_0^T, both E and B are constant. Also
integral p_(j,u)h_(j,u)=beta_j and the old weight alpha_j is constant.
Hence m_X,n_X and H_X do not vary through the fraction interval.

The chain rule gives

    H(u)-H_X=integral n_X(a)
                       KL(new velocity|a || old velocity|a)da>=0.

Therefore H' and H(1)-H(0) are exactly the derivative and edge of this
conditional-velocity entropy. Velocity gradients of log(n/m) also
ignore its position-only marginal factor. Substitution into WIC's
unchanged half-current and Young calculation proves BCI9, including
the positive anti-heat Fisher sign and all actual entropy endpoints.
The I_1 payment remains the separately proved DTE or NAC/FEB payment.

## BCIA5. Scope

The result rigorously removes information already visible in the
Gaussian-observed position from the increment-current history cost.
It does not say that these position entropies are constant across
physical times or different bridges. Their priors and covariances
change there. Incoming cohort information can remain in velocity or
latent history at arbitrarily small lag, so the critical chronology
integral and the terminal spatial edge remain open. No cross-time
cancellation or full DLG estimate is inferred.
