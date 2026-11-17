# Ordinary affine pressure also exceeds risk plus retained feature damping

Date: 2026-11-17 UTC. Author: /root.
Identifier: **ORD26**, version 1.
Status: complete scoped refinement of OAF26; separate audit requested.
The SIGNED pressure/score current remains open.

## 1. Exact restricted observation and actual law

Keep OAF26 v2, blob 276cefb0132555929a2162d4cd1ed17e960a2e15:
d=1, 3/2<sigma<2, ONE full natural q=1 law, compact spatial
start, eta velocity start, observation at time one, and the same
terminal or averaged fixed-gap SPATIAL reward. Put P_*=1+2sigma.

Choose the fixed Student position density with tail exponent b_obs
satisfying

    1<b_obs<2sigma-1=P_*-2.

This interval is nonempty. Keep its positive width epsilon_0
FIXED, independent of the remote reward scale D. OAF allows this
choice; its proof uses only b_obs>1 and a fixed positive width.

Use OAF's exact current affine fit and centered residual:

    F_D=a_D(Y)+b_D(Y)V, e_D=U_D-F_D,
    R_D=E e_D^2, M_D=E[e_D^2|V-vbar(Y)|^2],
    J_D=E[b_D(Y)^T Gamma_Q(V)b_D(Y)].

Then

    R_D asymp D^(-P_*),   J_D<=C D^(-P_*),
    M_D>=c D^(2-P_*),    M_D<infinity,

and hence

    M_D/(R_D+J_D)>=c D^2 -> infinity.                 (ORD1)

All constants can depend on this fixed observation profile and width,
but not on D. This is an ordinary positive-age statement, with no
incoming/source-prior substitution.

## 2. Every-output second moment at this fixed width

For a Student density
k_epsilon(z)=C_epsilon(1+|z/epsilon|^2)^(-b_obs/2),
the elementary triangle inequality gives, for all x,y,

    k_epsilon(y-x)/k_epsilon(y)
                         <=C_epsilon <x>^(b_obs).   (ORD2)

The actual spatial law at time one has a fixed compact mass:
choose R_0 with P(|X_1|<=R_0)>=1/2. On this ball the reverse
bounded-shift comparison gives
k_epsilon(y-X_1)>=c_(epsilon,R_0) k_epsilon(y).
Therefore its actual output density satisfies

    m(y)>=c k_epsilon(y),       EVERY y.             (ORD3)

The initial spatial position is compact and X'=V, so

    <X_1> <=C(1+sup_(s<=1)|V_s|).

NML's actual path moment theorem, with
p=b_obs+2<P_*, gives

    E[<V_1>^2 <X_1>^(b_obs)]<infinity.               (ORD4)

Combining ORD2--4 proves

    E[<V_1>^2|Y=y]
       =E[<V_1>^2 k_epsilon(y-X_1)]/m(y)
       <=C E[<V_1>^2<X_1>^(b_obs)]<=C               (ORD5)

uniformly over EVERY output. This is a fixed-width estimate.
Its constant may diverge as epsilon decreases; no uniform
zero-noise conditional moment theorem is claimed. It uses the
unchanged ordinary joint law, not product independence.

## 3. Exact retained damping

MAL at the fixed width and positive age gives Sigma(y)>=kappa I.
Conditional Schur for the actual affine fit then yields

    |b_D(y)|^2<=kappa^(-1) Var(U_D|Y=y).

Thus, using the OAF future-reward upper bound,

    int m|b_D|^2<=C E U_D^2<=C D^(-P_*).             (ORD6)

The complete natural generator satisfies
tr Gamma_Q(V)(v)<=C<V>^2, with every receiving mark retained.
Conditioning its nonnegative integrand on the SAME Y and using
ORD5--6 gives

    J_D<=C int m(y)|b_D(y)|^2
                              E[<V>^2|Y=y]dy
        <=C D^(-P_*).                               (ORD7)

OAF already proves the risk comparison, centered-pressure lower
bound and finiteness using the actual finite fourth moment.
Together they prove ORD1. The arbitrary conditional pressure center
has already been handled by OAF's uniform trimmed-block lemma.

## 4. What this closes and what remains

This resolves OAF's separate ordinary damping comparison for the
explicit restricted Student-tail range above. Both M<=C R and
M<=C(R+J) fail uniformly over this fixed-gap actual reward family,
despite finite fourth moments and every-output covariance coercivity.

It does NOT show that the signed physical current

    T=2 int m E_y[e(V-vbar) tensor(V-vbar)]:grad_y b

is large. Pressure and the predictor gradient can compensate each
other in their joint contraction. The example remains one-color
and has no nondegenerate native coarse face. The q=1 original class
is regular, so this is not a Holder counterexample.

The next task must address the JOINT signed pressure/score expression,
or add a genuinely two-color chronological premise. A separate linear
weighted-residual payment by risk plus retained feature damping is
now excluded at the stated ordinary-law scope.

Dependencies read in full: OAF26 v2 and its v1 proof, MAL26 v2,
NML v2, and NVR's full-natural Gamma_V upper bound. This final
refinement uses only their established statements and the explicit
Student ratio calculation above. Root owns publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.
