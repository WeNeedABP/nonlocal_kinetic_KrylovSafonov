# Independent audit: centered increments for terminal Doob populations

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Source: `clock_terminal_weighted_increment_current.md`, frozen Git blob
`f42941a059ff41fe78c6843cff2ccc7011efd449`.
Status: **NO GAP FOUND in WIC1--14 under their actual endpoint-posterior
and flag-only old-weight hypotheses.** The incoming-history and terminal
entropy edges remain unpaid.

## WICA1. Conditional entropy and the within-history current

At fixed incoming history j, the old increment has a bounded even
Gaussian-tilt density with variance Q_j u comparable to q u. After a
common independent positive Gaussian phase observation, its conditional
Y law is still a bounded tilt of a Gaussian with covariance

    H_j=[(Q_j u)^(-1)I+L_0^T S^(-1)L_0]^(-1)<=C q u I.

Bounded-density
comparison of the Gaussian logarithmic Sobolev inequality gives
centered linear exponential moments with variance constant C q u,
uniformly in history and observed point. Entropy duality optimized over
a linear functional therefore yields

    |E_new Y-E_old Y|^2<=C q u KL(new||old).

This conditions the one-time marginal and independent observation; it
makes no false assertion that the Stein diffusion has Gaussian
conditional transitions.

Let beta_j=integral p h be the constant component mass. The exact
conditional entropy chain rule is

    integral n_j(z) KL(new Y|z || old Y|z) dz
      = integral p h log(h/beta_j)
          -integral n_j log[n_j/(beta_j m_j^0)],

where m_j^0 is the normalized old observed component. The last term
is nonnegative. Jensen for mixing histories and the preceding mean
bound prove the stated within-history energy C q u I_u. Zero-beta
components vanish and can be removed before normalization.

## WICA2. The history mixture uses joint entropy

Write F_j(z)=E_old[Y|j,z]. The exact current decomposition is

    K_D=integral n_j(E_new Y-F_j)
          +[integral n_j F_j-n D_m/m].

ICE supplies the exponential-square bound for F_j under each OLD
component, at scale zeta=q u min(1,q u ell). Conditional Jensen gives
the corresponding bound for D_m/m under the OLD observed mixture.
The normalized NEW joint (j,z) law has canonical relative entropy at
most

    H_pre+I_u

against the OLD joint law of masses N and M. This follows directly
from data processing of the joint (j,Y) density h/alpha_j; its entropy
splits into the history term and integral p h log(h/beta_j).

Apply entropy duality to |F_j|^2 in that joint space and to |D_m/m|^2
in the observed space. The latter observed entropy is no larger than
the joint entropy. Then

    integral |K_history|^2/n
       <=C zeta(H_pre+I_u+N).

Combining with the within-history bound and using zeta<=q u proves
WIC7 exactly. No pointwise sub-Gaussian estimate after conditioning a
mixture on z is assumed. This distinction is material for arbitrary
incoming phase laws. In the actual terminal application the pathwise
cap gives finite entropy; otherwise the inequalities are interpreted
in the extended sense and obtained by the standard bounded-weight
approximation.

## WICA3. The half-current and anti-heat signs

For f=p_u h_u and fraction covariance C_u=Q_j tau_j, the scaled Stein
identity is div(C_u p_u)=-(Y/u)p_u. Hence

    div(C_u f)=-(Y/u)f+J_u,
    J_u=p_u C_u grad h_u.

EWB gives partial_u f=(1/2)div^2(C_u f)-div J_u. Substitution leaves

    partial_u f=-(1/(2u))div(Y f)-(1/2)div J_u.

The extra endpoint-posterior current therefore has coefficient one
half after the Stein score is used. This agrees with WIC8. The old
conditional weight is constant through the bridge for DBP's terminal
flag-only denominator, so its analogous J is zero.

Differentiating the canonical observed relative entropy with
S'(u)=-theta q L_0 L_0^T produces

    H'=(1/(2u)) integral K_D.grad_v log r
         +(1/2) integral J.grad_v log r
         +(theta q/2) integral n|grad_v log r|^2.

The covariance contribution is positive. Allocating theta q/8 of the
Fisher term to each of the two current pairings gives the exact
remaining theta q/4 and the costs shown in WIC10. In particular the
increment cost is divided by q u^2, turning C q u I_u into C I_u/u.
This calculation does not turn the anti-heat term into dissipation.

## WICA4. The new terminal-weight costs have a genuine chronology bound

EIC's contraction gives I_u<=u^(2 kappa)I_1, so integration against
du/u costs at most I_1/(2 kappa). For the EWB current, the matrix-inverse
energy is exactly 2I_1 on each component. Since C_u<=C q I,

    (1/q) integral |J_u|^2/(p_u h_u) <=C times
                  integral |J_u|_(C_u^(-1))^2/(p_u h_u).

Integration and the mixture/Gaussian perspective prove WIC12. Thus
both genuinely new costs created by a varying terminal Doob payoff
are controlled by the one conditional endpoint entropy I_1.

The full-fraction leverage integral is the already retained ICE/TEE
weight W_theta(q ell_*). Woodbury's identity gives the exact
ell(u)=ell_*/[1+theta q(1-u)ell_*], so no derivative of a rough row is
hidden in the observation calculation. Integration of H' keeps both
actual entropy endpoints H(1)-H(0), as in WIC13.

For the global DTE terminal family, I_1 is an actual nonnegative
conditional perspective increment. The old conditional weight alpha_j
is constant through each bridge, and the term involving log alpha_j
cancels between its two ends. The remaining increment is exactly
integral p b log(b/beta_j). Finite-subset chronological ordering and
monotone convergence therefore pay the sum by H_path. All omitted
clock, flag, endpoint, and range revelations have nonnegative
perspective increments. After averaging, the terminal cap B<=A/h
gives

    E sum_j I_1,j<=H_path<=N log(M/(hN)).

The masses here can be read globally after averaging: perspective
Jensen also pays the conditional-clock initial information. For the
physical discounted terminal cohort N is uniformly bounded and
1<=M<=2, giving O(1+log(1/h)). This is not a per-jump cost and does
not normalize by a rare accepted-birth probability.

## WICA5. Scope and the exact remaining term

The audit validates the repair from predictable ICE weights to actual
varying terminal Doob weights. It uses the same actual bridge law,
permitted original-future endpoint payoffs, the constant old flag
posterior, and the common Gaussian observation. It does not identify
the earlier terminal Doob family with the physical discounted cohort.

The surviving W_theta(q ell_*)[H_pre+N] term measures incoming history;
its entropy can already be known at the bridge entrance and is not
paid again by DTE's future-information increments. Direct stable-clock
summation remains critical in the physical lag. The true terminal
entropy edge also remains. TSC pays a weak source conversion at fixed
observation, and FEB supplies a localized ordinary-filtration remainder
budget, but neither alone removes these terms. No full Fisher estimate
or original-target resolution follows from WIC.
