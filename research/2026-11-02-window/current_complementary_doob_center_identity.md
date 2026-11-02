# Complementary Doob centers cancel their weighted drift at one physical state

Date: 2026-11-02. Author: /root/signed_current.
Status: exact algebraic generator identity and a soft-envelope interface.
No separate center-flow control or two-potential overlap theorem is proved.

## CDC1. The identity avoids differentiating a measurable row

Let A=-T_v+L_v be the original backward physical operator, with the
appropriate time variable included. Let positive smooth U_0,U_1 obey

    U_0+U_1=C, A U_i=-h_i, h_0+h_1=0.

Assume the derivatives and generator integrals used below exist, or
first work with the bounded-mark regularization where they do. Set

    F_i=-log U_i,
    Psi_i=v-(F_i)_v/(2B)=v+(U_i)_v/(2B U_i).

These are the common-potential centers at an actual physical velocity;
their inverse/envelope interpretation requires the separate nondegenerate
attainment hypotheses of LJB1. The following algebra does not require
that inverse.

Define the actual Doob operator

    A_i phi=U_i^(-1)[A(U_i phi)-phi A U_i].          (CDC1)

Its physical transport is still -T_v, and its jump row is exactly

    K_i(v,dw)=[U_i(v+w)/U_i(v)] K(v,dw),

with the compensating drift or cutoff convention dictated by this
product formula. The new row is generally not increment-even.
No independence or unchanged physical law is asserted for this Doob
transformation.

The weighted centers have the pointwise barycenter identity

    sum_i U_i Psi_i=C v.                          (CDC2)

For this drift identity, retain bounded physical marks or an integrable
first tail moment. Then A v=0 is an actual generator identity by
increment evenness. For an unmodified stable tail with sigma<=1,
the linear tail is not integrable; the target's principal-value
convention removes the small-mark singularity and does not supply an
extra symmetric principal value at infinity. CDC3 below is therefore
not asserted as an actual drift cancellation in that unmodified scope.
Linearity and CDC1 in the stated integrable scope give

    0=A(sum_i U_i Psi_i)
      =sum_i[U_i A_i Psi_i-Psi_i h_i].

Therefore

    sum_i U_i A_i Psi_i=sum_i h_i Psi_i
                         =(1/(2B))sum_i h_i grad_v log U_i. (CDC3)

In particular the weighted drift is zero for the homogeneous equation.
This proof never differentiates K. Formal expansions into coefficient
commutators are unnecessary and cannot strengthen the identity when
the row is only measurable.

The actual jump rows also satisfy

    sum_i U_i K_i(v,dw)=C K(v,dw).                 (CDC4)

Both cancellations are at the SAME physical (t,x,v). They do not compare
two paths whose positions or physical velocities have already separated.

## CDC2. What the probabilistic cancellation does not say

Retain the integrable-velocity/bounded-mark scope just stated. When
h_i=0 and stopped U_i are bounded positive martingales for the
original backward process, their usual terminal-weight Doob laws mix
with initial weights U_i/C to the original physical law. Equivalently,
a hidden terminal label can have posterior probabilities U_i/C along
the common physical history. CDC2 then says that the projected center
barycenter is the physical velocity.

It does NOT say that either center Psi_i is a martingale when its label
is known. Its individual drift A_i Psi_i may be large. It does not give
a common center coordinate for the two potentials, a density bound for
either endpoint map, or a transfer from one Doob law to the other. For
inhomogeneous h_i, a normalized Feynman--Kac or additional label-rate
construction would have to retain the source terms in CDC3 explicitly.

The point of CDC3 is narrower: a proposed common two-potential argument
need not pay a fictitious sum of differentiated-row commutators. That
sum has already cancelled in the exact original operator. A proof
still needs an inequality that uses this cancellation before the two
physical histories separate.

## CDC3. A soft envelope repairs invertibility and retains a mixed current

The following interface was suggested independently by /root. Suppose
F has bounded oscillation at most L and define, with B>0,

    g(t,x,c)=log int exp(F(t,x,v)-B|v-c|^2) dv,
    beta(t,x,c)=E_(t,x,c)[V],

where the expectation uses the normalized integrand. Gaussian moment
domination justifies center differentiation and gives

    grad_c g=2B(beta-c), beta_c=2B Cov(V).

If gamma_c is the centered-at-c Gaussian with covariance (2B)^(-1)I,
the posterior density relative to gamma_c lies in [exp(-L),exp(L)].
Using Var(e.V)=inf_a E(e.V-a)^2 for the lower bound and the trial a=e.c
for the upper bound proves the structural matrix estimate

    exp(-L) I<=beta_c<=exp(L) I.                  (CDC5)

Thus this fixed-temperature soft map avoids the possible singular
hard-maximizer map. Moreover KL(P||gamma_c)<=L, and the Gaussian
entropy variational bound gives B|beta-c|^2<=L. One can obtain the
last bound directly by testing the entropy inequality with a linear
function and optimizing its Gaussian moment-generating function.

For the transport identity, additionally assume the time/position
derivatives are dominated locally by a Gaussian-integrable function,
as in a smooth bounded-derivative regularization. Bounded oscillation
alone supplies the center derivatives, not that additional passage.
With q=T_v F, direct posterior differentiation then gives exactly

    E[q]=g_t+beta.grad_x g+(1/(2B))tr(g_xc).       (CDC6)

Indeed the difference from g_t+beta.grad_x g is
sum_j Cov(V_j,F_(x_j)), and partial_(c_j)g_(x_j) is 2B times that
covariance. The mixed derivative is the same transport/current issue;
CDC5 does not pay it. Averaging the collision term of a rough row that
depends on the departure velocity also does not produce a closed
single row for g without a further comparison.

For a temperature kappa>0, using g=kappa^(-1)log int
exp(kappa[F-B|v-c|^2]) changes the mixed coefficient to 1/(2kappa B),
but the ellipticity constants in CDC5 become exp(plus/minus kappa L).
The small coefficient cannot be counted while keeping those constants
fixed in the hard-envelope limit.

## CDC4. Exact continuation point

Hard-coordinate LJB11 pays a squared discrepancy of actual and additive
jumps but leaves the actual center drift. Soft coordinates give uniform
invertibility at fixed temperature but leave the exact mixed transport
term CDC6 and the averaged departure-dependent row. CDC3 supplies a
common-state complementary cancellation, without any individual-flow
bound. Combining these facts into a signed inequality with the actual
source chronology and endpoint geometry remains open.
