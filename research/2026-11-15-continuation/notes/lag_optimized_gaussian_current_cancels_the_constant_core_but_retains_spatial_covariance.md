# The optimized Gaussian current cancels the constant core and retains spatial covariance

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **OGC**, version 1.
Status: exact variational reduction in the ACTUAL CGN experiment.
No additional native current estimate or target resolution is claimed.

Use CGN version 1, blob `6de0be396a2b338be2c3f16453d5b474eeb911c4`,
and its unchanged LHP version 3 population. All expectations below
include the actual physical phase, immutable bit, full recorded large
history, and full independent Gaussian noise. Work first at a fixed
positive minimum lag. The original row q(t,X,V,w), its canonical natural
ground drift, and every small receiving mark remain the actual ones.

Write z=(f,d), C=(X^o+tau V^o,V^o), z=C+G, and
Bgrad=tau grad_f+grad_d. The Gaussian covariance is Sigma(tau).
The symbol c_X below is a scalar; X^o is still the hidden actual
corrected position, not a fresh independent position.

## 1. What the polynomial normal equations actually cancel

For a fixed history fiber let p_N be its joint least-squares polynomial
and R_N=I-p_N. For every admissible polynomial phi of degree at most N,

    E[R_N phi(H,z) | H]=0.                           (OGC1)

Gaussian integration by parts, applied to R_N Bgrad p_N, gives

    E[R_N Bgrad p_N . B_tau^T Sigma^(-1)G | H]
                                  =-E|Bgrad p_N|^2 | H.       (OGC2)

The second-derivative term is zero by OGC1. Also
(B_tau^T Sigma^(-1)z).Bgrad p_N has degree at most N, so its residual
expectation is zero. Subtracting it in OGC2 yields the exact identity

    E|Bgrad p_N|^2 | H
       =E[R_N Bgrad p_N . B_tau^T Sigma^(-1)C | H].   (OGC3)

Every identity in this paragraph is an ordinary finite-moment identity
on almost every history fiber. For the outer history integration OGC3
can always be read through its nonnegative left side, whose integral
is finite by LHP13a on a fixed positive lag interval. It does not assert
an unproved uniform bound for a conditional Gram inverse, or absolute
integrability of two separately expanded hidden-score terms over all
histories.

The inverse covariance is explicit. With the A,B,C constants of CGN2
(the scalar block constant C in that display is unrelated to the phase
center C used here), put D0=AC-B^2. Then

    B_tau^T Sigma^(-1)C=c_X(tau) X^o+kappa(tau)V^o,

    c_X(tau)=tau^(-1-2/sigma)
       [delta^2+(C-B)tau^(2/sigma)]
       /[A delta^2+D0 tau^(2/sigma)].                (OGC4)

Here kappa is CGN8. In particular

    a c_X~(1+1/sigma)/tau^2,
    a kappa~(1+1/sigma)/tau.                         (OGC5)

Thus the observable Euler score does cancel. The positive heat is
replaced by a latent spatial/velocity covariance, with the displayed
singular coefficients. It has not disappeared.

There is an equivalent completely Gaussian expression for the
spatial part. On each history fiber normal equations and integration
by parts give

    E[R_N X^o . Bgrad p_N | H]
       =E[((Sigma_FF-tau Sigma_DF)grad_f p_N
              +(Sigma_FD-tau Sigma_DD)grad_d p_N)
                                               .Bgrad p_N | H]. (OGC6)

This follows from X^o=f-tau d-(G_F-tau G_D). The observable first
two terms cancel by OGC1. It confirms that integrating this covariance
as though it were an independent free transport flux would reintroduce
the same Gaussian gradient energy.

## 2. Full-posterior form and its legality

Let u(H,z)=P(I=1 | H,z). The positive Gaussian convolution makes u
smooth on every nonzero history fiber. Its exact score identity is

    Bgrad u=Cov(I,B_tau^T Sigma^(-1)C | H,z)
            =-E[(I-u)B_tau^T Sigma^(-1)G | H,z].     (OGC7)

Consequently

    2a E|Bgrad u|^2
       =2a E[(I-u) Bgrad u .(c_X X^o+kappa V^o)].     (OGC8)

This full-posterior identity is globally absolutely integrable on
positive lag intervals. Indeed 0<=u<=1 and the second representation
in OGC7 imply

    E|Bgrad u|^2<=E|B_tau^T Sigma^(-1)G|^2
                                      =d kappa M_t(1).

The corrected phase has a finite second moment by LHP8; Cauchy--Schwarz
therefore also makes the right side of OGC8 absolutely integrable.
No derivative convergence of the polynomial projections is inferred
from their L2 density; OGC7--8 follow directly from Gaussian convolution.

The other differentiated identities below can likewise be justified
directly on each positive lag interval. For example a shift h in the
observed coordinates changes its Gaussian density by a likelihood
L_h(G) with moments of every order. For any nonnegative function of
the observation, its shifted marginal weight is
p(z)E[L_h(G)|H,z]. Jensen and Cauchy--Schwarz then bound the shifted
integrals of posterior derivatives by moments of Gaussian scores and
L_h. These moments are finite uniformly for physical |w|<=1 when
h=B_tau w and the minimum lag is fixed. Small second differences give
the required |w|^2 integrability against the full small Levy measure.

## 3. The exact small-row decomposition

For either a polynomial p_N or the full posterior u write p for the
predictor and R=I-p. Define

    Delta_w p=p(H,z+B_tau w)-p(H,z),
    E_w p=[p(H,z+B_tau w)+p(H,z-B_tau w)]/2-p(H,z),
    r_g(V,w)=g(V+w)/g(V),

    D_g[p]=E int_[|w|<=1] q(t,X,V,w) r_g(V,w)
                                      |Delta_w p|^2 nu(dw).    (OGC9)

The canonical natural drift must be combined with the compensated
small integral before making the next simplification. Original evenness
then gives, in symmetric truncation,

    L_(small,Q^g)p=PV int_[|w|<=1]q r_g Delta_w p nu(dw).

Expanding the squared loss and separating the ground ratio yields
EXACTLY

    J_sm[p]=-D_g[p]+C_q[p]+C_g[p],                   (OGC10)

    C_q[p]=2E R int_[|w|<=1](q-lambda) E_w p nu(dw),
    C_g[p]=2E R int_[|w|<=1]q(r_g-1)Delta_w p nu(dw). (OGC11)

The constant original lambda core drops from C_q: its truncated
constant-row generator applied to p_N is still an admissible
polynomial, so OGC1 applies. For the full posterior it is an observable
function and E[I-u|H,z]=0 applies instead. This does NOT cancel the
unmarked loss square D_g, and does not average q before its true
sending phase has been retained.

The Student ground commutator is genuinely paid. The bounds
c<=r_g<=C and |r_g-1|<=C|w| for |w|<=1, followed by Young's inequality,
give for every epsilon>0

    |C_g[p]|<=epsilon D_g[p]+C_epsilon E R^2.         (OGC12)

The full integral int_[|w|<=1]|w|^2 nu(dw) is finite. No coefficient
derivative and no truncated large receiving law is needed for OGC12.

For the full posterior the remaining row term has the literal marked
conditional-covariance representation

    C_q[u]=2 int p(H,z) int_[|w|<=1]
                 Cov(I,q(t,X,V,w) | H,z) E_w u(H,z)
                                                    nu(dw)d(H,z). (OGC13)

The mark w remains inside its own conditional covariance. Original
evenness permits E_w u but does not make this covariance vanish.
For a finite-degree projection, only the global polynomial form in
OGC11 is asserted; its residual is not conditionally centered against
every measurable function of z.

## 4. What remains in the complete current

Combining CGN7 and OGC10--12 gives, with the original source and
history cost still present,

    dE_N <=[-(1-epsilon)D_g[p_N]+C_q[p_N]
             +2a E|Bgrad p_N|^2+C_epsilon E_N]dtau
                                                     -S_N dtau. (OGC14)

The full posterior has the same directly derived current form where
its history boundary is interpreted as in LHP. The positive heat can
be written as OGC8, but replacing it by that covariance supplies no
additional sign. In particular the useful exact reduced obligation is
to pay the COMBINATION of C_q, heat, and the retained actual D_g,
using the synchronized native field/work. One must not count D_g a
second time after using it in OGC12.

## 5. A precise check on integrating the spatial covariance in time

The naive transport integration is not a closed identity involving
only a boundary and D_g. Here is its exact localized form, which also
shows the missing history and source terms. Fix a finite polynomial
degree and a standard finite-history/moment/positive-Gram localization.
Let dot p_N denote its explicit coefficient derivative with respect
to tau at fixed (H,z), and put

    K_N=R_N X^o.Bgrad p_N,
    C_N(tau)=E K_N.

The covariance has the weak reverse-time derivative

    C_N'=E[R_N X^o.grad_f p_N-R_N V^o.Bgrad p_N]
        +E[-dot p_N X^o.Bgrad p_N
                                  +R_N X^o.Bgrad dot p_N]
        +E[(a Delta_(Bgrad)-L_(small,Q^g))K_N]
        +L_hist[K_N]-B_t[K_N].                      (OGC15)

Here the small physical generator in the third line acts on the
output dependence, keeping X^o fixed. The large-history term is
exactly

    L_hist[K_N]
      =E int_[|w|>1] q^g(t,X,V,w)
        [K_N(H_t,z,X^o,I)
                     -K_N(H_t appended by (t,w),z,X^o,I)]nu(dw),

and B_t[K_N] is the literal retained first-birth expectation, including
its Gaussian observation at H empty. These two terms are SIGNED.
The new-history value means its own incoming/right trace, obtained
from that history's Gaussian-positive incoming Gram problem; it is
not an arbitrary extension of the old history's predictor.
In contrast to the squared-loss current, neither the incoming longer
history nor the first-birth term has a favorable sign here.

To verify OGC15, the explicit tau derivative of the ballistic center
cancels the actual X^o transport on every occurrence of p_N. Transport
on the separate X^o factor gives the displayed -R_N V^o.Bgrad p_N;
the derivative of Bgrad itself gives R_N X^o.grad_f p_N. The two
coefficient-derivative terms are the ordinary product rule. They do
NOT vanish by OGC1, because X^o is hidden. The two genuine jump
transitions and the first source give the final line exactly.

Removing this localization with a useful UNIFORM bound for all terms
in OGC15 would itself require a new estimate. LHP13a justifies the
squared-loss current; it does not supply such a bound for this
hidden-position-weighted signed primitive. Thus OGC15 is retained as
an exact localized test of the proposed integration, not presented as
a new global inequality. Dropping its coefficient derivatives, or
giving its signed history/source terms the squared-loss signs, would
be an error.

The variational cancellations therefore do remove the constant core
and the observable Euler score. They leave a definite actual-law
problem: control OGC14's marked coefficient covariance and latent
spatial heat covariance by the retained receiving square and the
native field work, with the true source/history faces intact.

