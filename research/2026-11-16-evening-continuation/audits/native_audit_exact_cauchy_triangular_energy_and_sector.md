# Independent audit: exact Cauchy triangular energy and midpoint sector

Date: 2026-11-17 UTC. Auditor: `/root/native_information`.
Target read completely and frozen before review:
`../notes/root_exact_cauchy_triangular_energy_and_midpoint_sector.md`,
**CTE26 v1**, Git blob **768bc5c678e68fee34aa5e6cd88f17f89bc75e0e**.

Load-bearing antecedent read completely:
`../notes/fourier_increment_weighted_common_information_sector_and_reverse_age_source.md`,
**ISC26 v2**, blob **ab9184e622f2b62cfdedd174beec4cf1219866db**.
I also reconstructed the exact postbirth sink in my JKS26 v1,
**4b2627d457b89d21a0e9c49580a8a56ea305fada**, now separately audited
by the root at **2b35cc173357f0d7836907c620ab9a5b62f25f2d**.

## Verdict and independence

**NO GAP FOUND in CTE26 v1 at its written one-dimensional, order-one,
original bounded-even-row scope.** The full native source and the
critical clock remain open, exactly as stated. No natural-row transfer,
adjacent-gap substitution, or target theorem follows from this audit.

The root and Fourier worker developed the sector/kernel calculation.
I did not supply its kernel identity, midpoint estimate or optimized
constants before this review. My prior work on JKS supplies only the
separate receiving-sink bookkeeping and is disclosed. This audit
reconstructs the analytic proof; it does not rely on the numerical
experiment or on another reviewer's conclusion.

## 1. Exact rational integral and sharp kernel coefficient

The normalization nu(dh)=dh/(pi h^2) gives symbol -|xi| and the
Cauchy semigroup p_a(y)=a/[pi(a^2+y^2)]. Under y=a r and h=a s,
the triangular energy scales as a^(-2) I_1(r); division by p_a gives
a^(-1) I_1(r)/p_1(r). Thus reducing to a=1 is correct.

For z=y+h and A=1+y^2, the difference of the two reciprocal quadratic
denominators is (y-z)(y+z)/[A(1+z^2)]. Squaring cancels the entire
(z-y)^2 in the Levy denominator. Keeping both factors pi and the
factor 2 in the triangular denominator gives exactly

    I_1(y)=[1/(2 pi^2 A)]
            int (z+y)^2/[(z^2+1)(z^2+A+1)] dz.

The odd term 2zy integrates to zero absolutely. The remaining
numerator is z^2+A-1. Multiplying CTE5's two partial fractions by
their common denominator gives

    ((A-2)/A)(z^2+A+1)+(2/A)(z^2+1)=z^2+A-1.

Using int dz/(z^2+c^2)=pi/c, then dividing by p_1(y)=1/(pi A),
gives precisely

    I_a(y)/p_a(y)
      =[1/(2a)] [1-2/A+2/(A sqrt(A+1))].

This bracket is at most one since sqrt(A+1)>1. Its nonnegativity
comes from the original nonnegative absolutely integrable expression;
no sign conclusion is taken separately from the partial fractions,
whose first coefficient is negative near A=1. At A=1 the bracket is
sqrt(2)-1, and as A tends to infinity it tends to one. The upper
coefficient 1/(2a) is therefore the best uniform coefficient, with
supremum approached in the tail. The scaling and the origin value
in CTE2--3 both check.

## 2. Endpoint symmetrization and the retained subtraction

At each physical mark w let h=tau w, K'=K(y+h), and d=u(y+h)-u(y).
The map (y,w)->(y+h,-w) preserves dy nu(dw), sends K to K', sends
d to -d, and leaves kappa=(K'-K)^2/[2(K'+K)] unchanged. It acts at
the SAME latent state; F is not translated or refitted.

The scalar identity

    (F-(u+u')/2)^2
       =[(F-u)^2+(F-u')^2]/2-d^2/4

therefore gives the exact CTE8 after endpoint integration. The two
endpoint loss integrals are identical under the involution. The
subtracted term is genuinely nonnegative, and J itself is nonnegative
from its midpoint-square definition. No independent-copy prior has
been introduced in this step.

Changing variables h=tau w gives

    dw/(pi w^2)=tau dh/(pi h^2).

Consequently the pointwise triangular estimate is
int kappa nu <=tau K/(2a)=K/(theta tau), since a=theta tau^2/2.
Multiplication by (F-u(y))^2, latent expectation, and output
integration prove J<=G2/(theta tau). The subtraction in CTE8 can be
discarded for this upper bound but has not been omitted from the
identity. All marks, including the complete Cauchy tail, are retained.

## 3. Current identity, signs and the precise Cauchy factor

For the immutable birth-measurable F, weighting the same actual law
by F preserves its common-row forward equation. ISC8 follows by
the perspective derivative 2u dn-u^2 dm. The physical row contributes
-int E[qK]d^2+2 int E[(F-u)qK]d; reverse copy contributes +theta D2.

Write a0=(lambda+Lambda)/2 and B_w=E[(q_w-a0)K]. Evenness of the
ORIGINAL q_w in w permits output endpoint integration. The coefficient
part multiplying d^2 cancels as in ISC9--10. A second application of
the endpoint involution replaces F-u in the remaining increment
pairing by F-(u+u')/2. This proves CTE10 with sign

    -(a0-theta)D2 - int d E[(q-a0)(K'-K)(F-(u+u')/2)].

The signed effective row q-theta need not be positive. This is an
algebraic difference of two positive-law generators, and the exact
identity is still valid. The estimate only needs theta<a0, so that
the displayed deterministic square coefficient is positive. The
copy may have theta>lambda without changing the physical row or
violating the calculation's stated scope.

To check the delicate factor, |q-a0|<=R/2 and weighted Cauchy give

    E[|(K'-K)e|]
      <=sqrt(E[(K'+K)/2])
           sqrt(E[2(K'-K)^2 e^2/(K'+K)])
      =2 sqrt(M E[kappa e^2]).

The 2 cancels the 1/2 in R/2. Thus the coefficient is exactly R in
CTE11's upper bound, not R/2 and not 2R. Further Cauchy on (y,w)
uses int M d^2=int m d^2=D2 by the same endpoint involution. With
Section 2 this yields R sqrt(D2 G2/(theta tau)).

Completing -c x^2+R sqrt(G2/(theta tau)) x gives the coefficient
R^2/[4theta(a0-theta)]. It is minimized over theta in (0,a0) at
theta=a0/2, yielding R^2/a0^2=4rho^2. If chi a0 D2 is reserved,
the remaining negative coefficient is (1-chi)a0-theta. Optimizing
theta times this coefficient gives theta=(1-chi)a0/2 and

    4rho^2/(1-chi)^2.

All retained-fraction constants and the allowed 0<=chi<1 range
are correct. The proof does not establish optimality of this final
sector constant, and CTE explicitly does not claim it.

## 4. Positive Stieltjes transfer and weak-law legality

For 1<gamma<2 the identity

    x^gamma=[sin(pi(gamma-1))/pi]
              int_0^infinity x^2/(x+s) s^(gamma-2)ds

follows by s=xt and the Euler beta integral; the prefactor is positive.
For each s use the same latent measure with finite base (F+s)mu and
immutable label F/(F+s). Birth measurability, or the explicitly
assumed enlarged-filtration common-row property, is essential here.
An arbitrary future label is not permitted.

The base posterior is u/(u+s). Its directed quadratic dissipation,
including the sender base factor m(u+s), equals m D_(h_s)(u,u')
for h_s(x)=x^2/(x+s), since

    D_(h_s)(a,b)=s^2(a-b)^2/[(a+s)(b+s)^2]
               =(a+s)|a/(a+s)-b/(b+s)|^2.

This confirms both the orientation and the lack of an extra factor.
Positive integration yields exactly the stated D_gamma and G_gamma,
with the same constants independent of s, base mass and gamma. At
gamma=2 the square theorem applies directly. Finite time-integrated
identities, positive dissipation and bounded labels justify Tonelli,
dominated convergence for gaps, and Fatou for the nonnegative energy.

At a fixed positive copy floor, the focal coordinate X_t+(T-t)V_t
has no ballistic drift. Its convolved densities have L1 absolutely
continuous time evolution from the paired original generator: second
kernel differences pay small marks and kernel mass pays large marks.
Thus no velocity first moment is needed to split a transport term.
The perspective first derivatives are bounded on 0<=n<=Lm; positive
denominator regularization gives the chain rule as in ISC Section 6.

For completeness, the Cauchy score bounds also directly imply
|u'_(y)|<=C L/a at each fixed floor. Combining this with |u|<=L
makes D2 finite. The triangular estimate makes the centered cross
term absolutely integrable by Cauchy. Symmetric finite-annulus
identities therefore pass to the full marks without any derivative
of q or any approximate-law substitution. The individual unpaired
physical first increment remains a principal-value expression until
the paired cancellation is performed.

Since the full immutable moment is conserved between sources,
dG_gamma(T-tau,tau)/d tau=(partial_t-partial_tau)P_gamma. The sign
in CTE15 is correct.

## 5. Literal source and genuine receiving sink

For incoming observed base b and posterior v, the physical source
first variation is h^(-1)[P(B)-P(mu)-int b D_gamma(v,u)]. Combining
it with h^(-1)[H(B)-H(mu)] and reversing physical time gives exactly

    h^(-1)[G(mu)-G(B)-int b D_gamma(v,u)].

The posterior in the refit is CURRENT u and the measure is the
literal incoming B. This term remains unsigned overall. There is no
replacement by a source-optimized risk without its refit correction.

For a positive physical exit measure E at the actual receiving state,
the full label moment loses F_received^gamma, while the observed
perspective loses u^gamma+gamma u^(gamma-1)(F_received-u). Their
difference is D_gamma(F_received,u). Thus physical time loses that
nonnegative quantity and reverse time gains it. This checks the
postjump state, Bregman orientation, sign, and boundedness for bounded
F. It applies equally to a positive boundary exit measure when one
has the corresponding stopped Dynkin formula.

CTE's bounded-even-row theorem is explicitly for the original law.
JKS's actual exit estimate can pay this bounded sink whenever that
same population and stopping chronology supply its hypothesis; this
observation is not an identification of the original row with the
unbounded, non-even natural ground row. ISC Section 7 is the separate
natural-row result. The ordinary source must remain the original one.

## 6. Scope of the result

The calculated error is still c G/tau for nonzero contrast. Its
logarithmic-scale amplification grows exponentially, and the reciprocal
has finite integral for every c>0. The model G(tau)=G(tau0)
(tau/tau0)^c checks the stated positive-coarse/finite-log-fine
limitation. An additional use of dissipation or actual source chronology
is needed. No issue was found with CTE's explicit refusal to claim an
integrable clock, density theorem, adjacent-copy replacement, or
resolution of the authoritative target.
