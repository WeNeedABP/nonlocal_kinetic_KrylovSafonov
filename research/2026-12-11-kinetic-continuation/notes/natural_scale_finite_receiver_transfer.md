# A stronger full receiving bound at the natural power scale

11 December 2026, entropy worker. Claim **NRT39**. Written auxiliary
lemma in the setting of FRT39, finite_receiver_transfer.md. All input
definitions, assumptions and current conventions of FRT39 are retained.

## Result

Set delta=p+1/k, ell=log[e(k+2)U/Z]. In **both** (1) and (2) of
FRT39 the lower bound can be improved to

    -C Lambda kappa^sigma Z [delta ell]^(sigma/2).              (N1)

In particular for Gamma=p Sigma and k>=1/p this gives the physical
scale ||Sigma^(-1/2)L||^sigma, up to the gap logarithm. The constants
are independent of the prior and p,k. There is no native energy
payment in the immutable-tag form (1). The amplitude version (2)
keeps k times the actual native energy. No assertion about a history
optimizer, copying, or the target estimate is added.

## 1. Separate the nonnegative overlap and the scalar contribution

Put A_i=P R_i, H=(R_0+R_1)^p, O=R_0^p+R_1^p-H. Then
0<=O<=min_i R_i^p<=H<=1. GEM38 G3--G4 give

    int P O <= 2Z,    int P(1-H)<=2Z/k.                       (N2)

With l=log B_i, C0=t0(1-p) and J of FRT39, set
G(l)=c[J(l)-J(0)]. Evaluation at the minimizing t=t0 for l=0
gives C0+cJ(0)=1. The exact source gap is

    h_i=C0 K*O+G(l)-C0 K*(1-H).                                (N3)

There is also a pointwise lower support for the last two terms.
Since H^(-(1-p)/p)<=R_i^(p-1), Jensen gives
K*H>=B_i^(-p/(1-p)). Hence at EVERY source, including receivers,

    h_i>=C0 K*O+S(l),    S(l)=G(l)-C0(1-exp(-p l/(1-p))).      (N4)

For the canonical scalar at l one has B_i=b_i^(1-m)[1+k(1-b_i)]
and G'(l)=t0 p b_i[1+k(1-b_i)]>0. Consequently

    S'(l)/G'(l)=1-[b_i/(1+k(1-b_i))]^(1/(1-p))=:rho_i.        (N5)

This lies in [0,1] and increases with l>=0, since b_i decreases.
Thus S, as a function of G, is increasing and convex. In particular

    S(l')>=S(l)+rho_i [G(l')-G(l)].                           (N6)

Here rho_i is evaluated at the sender, even for a finite shift.
The integrated old error in this lower support satisfies

    sum int [G(l)-S(l)]dnu_i <= C delta Z.                   (N7)

Indeed B_i^(-p/(1-p))=b_i^((2-p)/(1-p))
[1+k(1-b_i)]^(-p/(1-p)). Use 1-b_i^a<=a(1-b_i) for a>=1,
1-(1+x)^(-q)<=qx for q,x>=0, and sum int (1-b_i)dnu_i=Z/k.

## 2. A global second-order lower estimate for the output overlap

In whitened coordinates let m_i(y) and m_P(y) be conditional means
of -xi under the posteriors for A_i and P respectively. The A_i
posterior uses b_i^m nu_i and the P posterior uses sum nu_i.
These are output-dependent vectors, distinct from the exponent m.
Write

    D(y)=log E_P[exp(|xi|^2/4) | y]>=0.

Then int P exp D=2^(n/2) U. At each output the conditional exponential
is finite by Gaussian decay against finite source measures. Jensen
and b_i^m nu_i<=sum nu_i imply

    |m_P|^2<=4D,       |m_i|^2<=4[D+log(1/R_i)].               (N8)

For the ordinary base we will use, uniformly in u,

    log[P(y+Gamma^(1/2)u)/P(y)]
        <=u.m_P-r^2/2+C r^2(1+D),    r=|u|.                  (N9)

Here is a direct verification. Under the P posterior take an independent
copy xi' of xi. Jensen bounds the centered moment generating function
by E exp(u.(xi'-xi)). Put N=1+D. Jensen applied to the fractional
power 1/N gives E exp(|xi|^2/(4N))<=e. Thus the symmetric difference
V=xi'-xi has E exp(|V|^2/(8N))<=e^2. Its even moments satisfy
E |V|^(2j)<=e^2 j!(8N)^j. Since (2j)!>=(j!)^2 the exponential
series is bounded by 1+e^2[exp(8N r^2)-1]<=exp(8e^2 N r^2).
The exact Gaussian ratio proves (N9). For each A_i the reverse
one-sided bound u.m_i-r^2/2 follows directly by Jensen.

At y let i minimize A_i, j be the other index, and x=log(A_j/A_i)>=0.
Use any measurable tie choice. Put

    chi(x)=log[1+exp(p x)-(1+exp x)^p]   (x real).

This function has |chi'|<=C p on R and
|chi''(x)|<=C p exp(-(1-p)|x|). Indeed for x>=0 the expression
inside the logarithm equals
1-exp(p x)[(1+exp(-x))^p-1]. The subtracted term and its first
two derivatives are bounded by C p exp(-(1-p)x), and the term
itself is <=p exp(-(1-p)x). Use chi(-x)=chi(x)-px for x<0.
It follows for every v in R, x>=0, that

    chi(x+v)>=chi(x)+chi'(x)v-C p v^2/(1+x).                  (N10)

For x<=1 use the global second derivative bound. For x>1, use
the exponential bound when |v|<=x/2, and the first derivative
bound 2Cp|v| for the remainder otherwise.

The function A_0^p+A_1^p-(A_0+A_1)^p is increasing in each
positive input. Insert the two Gaussian lower bounds for A_i,A_j
in its numerator and (N9) for its denominator P^p. In the resulting
ratio factor out A_i^p, so (N10) applies with v=u.(m_j-m_i)
even if the ordering flips. Using exp(t)>=1+t gives

    O(y+Gamma^(1/2)u)>=O(y)+u.Q(y)-C p r^2 O(y) D_*(y),
    Q=O[p(m_i-m_P)+chi'(x)(m_j-m_i)],
    D_*=1+D+|m_j-m_i|^2/(1+x).                                 (N11)

The common Gaussian factor exp(-p r^2/2) has canceled exactly.
We record the integrated estimates

    p int P O D_* <= C_n delta Z ell,
    int P |Q|^2 <= C_n p Z ell.                                (N12)

For the first, int P O(1+D)<=C_n Z ell by (N2), O<=1 and
int P exp D=2^(n/2)U. For instance split at D=2ell and bound
the tail by D<=C exp(D/2). By (N8), |m_j-m_i|^2/(1+x)
is at most C[1+D+log(1/R_j)], since log(1/R_i)=x+log(1/R_j).
As R_j>=H^(1/p)/2 and O<=H,

    int P O log(1/R_j)
       <=(log 2) int P O + (1/p) int P H(-log H)
       <=C Z+2Z/(pk).

For the second inequality of (N12), by (N8) and |chi'|<=Cp,
the missing uncompensated log(1/R_i) integral is bounded by

    int P O log(1/R_i)
       <=(1/p)sum_a int P R_a^p(-log R_a^p)<=C Z ell/p

using GEM G7 and O<=min R_a^p. Since O^2<=O this proves (N12).

For K*O at z+Lw, change variables by Gamma^(1/2)u in the output,
then apply (N11) inside the OLD Gaussian at z. The linear term
is u.(K*Q)(z). Its integrated squared size is <=C_n p r^2 Z ell
by conditional Jensen. The total error is <=C_n delta r^2 Z ell.
These statements follow by Fubini with (N12), without translating
the source priors or changing the optimized decisions.

## 3. Scalar shifts at the two radii

It suffices to treat r<=1/sqrt(delta ell). Use FRT39's (7) and
Taylor remainder for the J term, now at this larger radius.
Indeed epsilon r^2<=1 and epsilon r |xi|<=sqrt(p)|xi|/sqrt(ell).
For dlambda=p b_i^m D_i dB as in FRT39, the mass is <=2 delta Z
and its exponential moment at p|xi|^2/4 is <=C_n p U. Thus (5)
of FRT39 has right side C_n delta Z ell. We obtain

    G(l')-G(l)>=u.V_i-e_G,
    V_i=t0 int K(y-z)p b_i^m D_i(y) xi dy,
    sum int e_G dnu_i<=C_n delta r^2 Z ell.                    (N13)

The errors are nonnegative. For each source int K p b_i^m D_i
<=p a_i<=2 p k. Cauchy--Schwarz therefore gives

    sum int |V_i|^2/k dnu_i
       <=C p int |xi|^2 dlambda<=C_n delta Z ell.             (N14)

If r<=1/sqrt(ell), use the exact scalar representation (N3).
Apply FRT39's ordinary Gaussian shift estimate to K*(1-H).
By (N2) its joint mass is <=2Z/k and its exponential moment
at |xi|^2/4 is <=C_n U. In FRT39 (5) the bound is therefore
C_n Z ell/k since exp(-2ell)U<=Z/k. The integrated error is
<=C_n r^2 Z ell/k and the squared slope integral is <=C_n Z ell/k
by conditional Jensen and 0<=1-H<=1.

If 1/sqrt(ell)<r<=1/sqrt(delta ell), use (N4)--(N6) at the
receiver instead. The lower comparison for the scalar change is
rho_i[u.V_i-e_G]-(G(l)-S(l)). The last integrated loss is
<=C delta Z<=C delta ell r^2 Z by (N7). The squared slope estimate
remains (N14) since 0<=rho_i<=1. This step avoids any estimate of
the shifted negative part K*(1-H) beyond its small Gaussian radius.

## 4. Stable marks and scope

Combining these estimates gives a nonnegative e_i and an odd-in-u
linear term A_i^lin (selected according to the two symmetric radii)
such that for r<=1/sqrt(delta ell),

    h_i(z+Lw)>=h_i(z)+A_i^lin-e_i,
    sum int [e_i+|A_i^lin|^2/k]dnu_i <= C_n delta ell r^2 Z.

Apply FRT39's scalar minimization for the literal receiving
amplitude. Adding the two orientations eliminates A_i^lin.
For r>1/sqrt(delta ell) use the same large-mark estimate as FRT39.
This proves (N1) by integrating min(1,delta ell kappa^2 |w|^2)
against the full stable measure. The lower comparisons also prove
the negative-part assertion after pairing.

The term k^(-1) in delta is not proved necessary. For k>=1/p the
natural scale follows even on arbitrary finite tagged priors.
At that scale the result is a finite physical lower bound, not a
small relative coefficient. The remaining history and covariance
obligations in SKM38 are unchanged.
