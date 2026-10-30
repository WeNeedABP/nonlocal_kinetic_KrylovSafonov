# Uniform stationary transition kernels and endpoint information capacity

Date: 2026-10-30. Derivation proposed by `/root`; proof and scope audit by
`/root/bridge_intrinsic_energy`.
Status: proved auxiliary consequence of UMR. The bounds are conditional
on one frozen incoming history and do not control an incoming-history
posterior or the kinetic spatial current.

Inputs: SDK, blob `793d9e87978f113b1b146d3c265e72f5d867919b`; UMR,
blob `1f43e4e251e40b96d9b2bfac37e827fccf7dbe1f`; and the actual SLC/SDR
endpoint-disintegrated attachment. Write p=f g, where g is the standard
Gaussian probability density, a<=f<=b, integral f g=1, and
`ell I<=tau_f<=L I`. The stationary reversible generator is

    L_f=.5 tau_f:D²-.5 z.grad,       A_f=-L_f,
    E_f(h,h)=.5 integral grad h.tau_f.grad h p.

Set c=a ell/b=2 kappa>0, with kappa as in EIC. All logarithms are natural.

## SKI1. Min-max eigenvalue comparison

UMR identifies the common form domain as V=H1(g) and proves that V embeds
compactly into H=L2(g). Norm equivalence transfers this compactness to
L2(p). The shifted resolvent maps L2(p) boundedly into V, so its composition
with that compact embedding is compact. Consequently A_f has a complete
orthonormal eigenbasis in L2(p), eigenvalues of finite multiplicity

    0=lambda_0(f)<=lambda_1(f)<=... -> infinity.

The zero eigenspace consists exactly of constants: zero form energy
implies zero weak gradient, and R^d is connected. Use phi_0=1.

Let A_g be the Gaussian OU operator with form
`E_g(h,h)=.5 integral |grad h|² g`. For every nonzero h in V,

    E_f(h,h)/||h||²_(L2(p))
                  >=(a ell/b) E_g(h,h)/||h||²_(L2(g)).     (SKI1)

The finite-dimensional subspaces in the min-max characterization are the
same algebraic subspaces of V for both equivalent norms. Applying SKI1
inside the supremum and then the infimum gives, with multiplicities,

    lambda_j(f)>=c lambda_j(g),       j>=0.              (SKI2)

The Gaussian Hermite basis diagonalizes A_g: the multi-index n in N^d
has eigenvalue |n|/2. This follows from the one-dimensional Hermite
identity `H_n''-z H_n'=-n H_n`, tensorization, and completeness of the
Gaussian orthogonal polynomials. Therefore, for every t>0,

    Tr(P_(f,2t))
       =sum_j exp(-2t lambda_j(f))
       <=sum_(n in N^d) exp(-c t |n|)
       =(1-exp(-c t))^(-d).                            (SKI3)

In particular P_(f,t) is Hilbert-Schmidt for every positive time. This
uses only uniform ellipticity and bounded comparison with the Gaussian
invariant measure; no regularity of tau_f is required.

## SKI2. The spectral kernel is the actual stationary two-point density

The series

    k_(f,t)(z,w)=sum_j exp(-t lambda_j(f)) phi_j(z)phi_j(w)

converges in L2(p tensor p), by SKI3. It represents P_(f,t), is symmetric
almost everywhere, and satisfies

    integral k_(f,t)(z,w)p(w)dw=1,  for p-almost every z,
    ||k_(f,t)||²_(L2(p tensor p))=Tr(P_(f,2t)).           (SKI4)

The first identity follows from P_t 1=1. Positivity preservation of P_t
implies nonnegativity of k almost everywhere: test its representation
against nonnegative state functions in both variables, use a countable
determining algebra in the second variable, and then the positivity of
the resulting row signed measures. Thus k p tensor p is a probability.

Under UMR's actual stationary law, for state sets A,B,

    P(Z_0 in A,Z_t in B)=integral_A P_t 1_B(z)p(z)dz.

The kernel representation identifies this probability as
`k_(f,t)(z,w)p(z)p(w)dz dw`. Hence the L2 kernel describes the stationary
two-point law of the constructed diffusion, rather than an unrelated
analytic operator. No assertion at every exceptional deterministic
starting state is needed.

Let C_(f,t) be this two-point law. Since its reference product measure
has mass one and k has mean one,

    chi²(C_(f,t) || p tensor p)
       =Tr(P_(f,2t))-1
       <=(1-exp(-c t))^(-d)-1.                         (SKI5)

Jensen's inequality under the probability with density k gives

    Information(Z_0;Z_t)
       =integral k log k d(p tensor p)
       <=log integral k² d(p tensor p)
       <=-d log(1-exp(-c t)).                          (SKI6)

The finite L2 norm justifies this relative-entropy bound, with the usual
0 log 0 convention. These are integral density bounds, not a pointwise
heat-kernel estimate or a uniform total-variation contraction coefficient.

## SKI3. Dilation and a full bridge-start information integral

For the actual dilation bridge `Y_u=sqrt(u)Z_(log u)`, the gap from
log u to zero is t=-log u. Invertible scaling of either coordinate
preserves chi-square divergence and mutual information. Thus

    chi²(Law(Y_u,Y_1) || p_u tensor p)
                    <=(1-u^c)^(-d)-1,                  (SKI7)
    Information(Y_u;Y_1)<=-d log(1-u^c),    0<u<1.       (SKI8)

The information bound is integrable at BOTH ends against du/u. In fact,
put r=u^c and expand the nonnegative logarithmic series to obtain

    integral_0^1 Information(Y_u;Y_1) du/u
       <=(d/c) integral_0^1 [-log(1-r)] dr/r
       =(d/c) sum_(n>=1) 1/n²
       =d pi²/(6c).                                   (SKI9)

The chi-square bound itself is not integrable at u=1 in positive
dimension; SKI9 uses the logarithmic entropy bound, not an illicit
chi-square integral. Near u=0 the information bound is O(u^c), while
near u=1 it has only a logarithmic singularity.

Let P_u denote the sigma field generated by the auxiliary bridge path
through u. UMR's Markov property implies that Y_1 is conditionally
independent of P_u given Y_u. Since Y_u is P_u-measurable, the mutual
information chain rule gives the exact equality

    Information(Y_1;P_u)=Information(Y_1;Y_u).           (SKI10)

Here P_u may equivalently be represented by the continuous path random
element on [0,u], a standard Borel space. This is a progressive-past
bound, not merely a state-projection bound.

## SKI4. Joint Borel versions without selecting an eigenbasis

The spectral construction proves existence and bounds for every fixed
f and t. A jointly measurable eigenbasis is unnecessary. UMR already
provides a Borel map f->R_f into stationary continuous-path laws. Joint
evaluation at times 0 and t makes

    (f,t) -> C_(f,t),     t>0,

an everywhere-defined Borel probability kernel. The invariant densities
p_f may be chosen jointly Borel and positive by SDK/SDR's representative
construction. For each (f,t), SKI2 says C_(f,t) is absolutely continuous
with respect to Lebesgue measure, and hence to p_f tensor p_f.

For an explicit joint density version, take dyadic cubes Q_n(z,w) in
R^(2d) and the Borel functions

    C_(f,t)(Q_n(z,w))/Leb(Q_n(z,w)).

Their limiting upper value, assigned zero if nonfinite, is a joint
Borel Lebesgue-density version by the differentiation theorem for each
fixed parameter. Divide by p_f(z)p_f(w). On any exceptional row where
its p_f integral is not one, replace that row by the constant density
one. This exceptional set of rows is Borel and p_f-null for every fixed
(f,t). The result is a jointly Borel conditional-probability version
whose stationary integral identities and all SKI bounds hold for every
(f,t). It need not satisfy a transition semigroup identity on exceptional
starting states; no such assertion is used.

The same construction with t=-log u provides measurability in the
fraction u. All integrated-u assertions are therefore legitimate by
Tonelli. No uncountable intersection of pathwise exceptional sets is
being taken.

## SKI5. Insertion into the existing physical law

Condition on the permitted original incoming history and common clock
at an actual atom. Its frozen parameter f and scale Q are then fixed,
and SLC gives precisely the endpoint density p_f. SDR/UMR attach the
auxiliary path independently of all remaining original data given this
endpoint. Consequently, for ANY standard Borel random element B formed
from the original physical data, including its whole future, the
conditional channel is

    B -> Y_1 -> auxiliary bridge past through u.

Data processing, SKI8 and SKI10 give

    Information(B;auxiliary past through u | fixed incoming history)
                           <=-d log(1-u^c),             (SKI11)
    integral_0^1 Information(B;auxiliary past through u
                         | fixed incoming history) du/u
                           <=d pi²/(6c).                (SKI12)

These bounds allow an infinite-valued original-future label and require
no finite prior entropy for it. Equivalently, they hold after averaging
the displayed conditional informations over the incoming histories.
Physical affine velocity scaling does not affect them. The universal
parameter construction and the actual Palm endpoint law justify each
fixed-fraction conditional assertion at every actual atom outside an
actual null set; the integrated-fraction assertions follow by measurable
conditioning and Tonelli.

The incoming history remains conditioned upon throughout. Its own
information, or its posterior under a spatial/velocity observation, is
not bounded by SKI11. Summing a fixed positive per-bridge budget over an
infinite-activity clock is also not justified by these estimates alone.
The kinetic chronological current and original exact target remain open.
