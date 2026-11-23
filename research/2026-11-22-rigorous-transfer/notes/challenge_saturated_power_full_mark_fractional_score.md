# A full-mark fractional score from the saturated power constraint

Date: 22 November 2026 UTC. Author: `/root/proof_challenge`.
Identifier: **SFG35**. Status: proved auxiliary source-score inequality; independent audit requested. The observed Gaussian Fisher transfer remains separate.

## 1. Exact current and statement

Use FPC35, `communication_disjoint_power_field_colors_and_complete_current.md`, exact **344dcc32223b4817dd9fc03417fe81426c4461f4**, audited at **90e0ff1e614c94ca4f88e0f084f8cdc50243571c**. Its active colored current has source prefactor `u^k phi/2`, normalized true receiver powers, and a nonnegative paired-curvature reserve. SCW35, `challenge_saturated_power_cap_paired_scalar_and_headroom_window.md`, exact **7088fe67d26e4d509651a761cc66de3a164ddeca**, supplies the constrained scalar completion; its independent audit is **0c213059d3c5a5b1ee955d67cad28db242a50716**.

Fix one actual source z. Let phi=K_Gamma^*v be its actual positive Gaussian-backprojected Euler test, with positive-definite covariance Gamma. Assume this backprojection and its local derivatives are finite, as they are in the fixed-stage FPC construction. A physical mark w in R^d acts by h_w=Lw in phase space. Put

    g=L^T grad log phi(z),
    kappa=||Gamma^(-1/2)L||,
    nu(dw)=|w|^(-d-sigma)dw,       0<sigma<2.

Suppose `0<a<=q(z,w)=q(z,-w)<=b`, k>=4, and 0<u<=1. There are constants

    h_*=h_*(d,sigma,a/b)>0,
    c=c(d,sigma,a)>0,     C=C(d,sigma,a,b)<infinity,

independent of k, the prior, the field stage and Gamma, such that whenever

                         (k-1)log(1/u)<=h_*,        (G1)

the complete active colored current C_i of FPC15 satisfies the pointwise bound

    C_i(z)>=u^k phi(z)[c|g|^sigma-C kappa^sigma].    (G2)

Every small and large mark is retained. No Hessian upper bound for log phi is used; its Gaussian SEMICONVEX lower bound suffices. The nonnegative paired-curvature reserve may be retained in addition to G2.

This is a score of the SOURCE BACKPROJECTION phi. It has not been identified with the output posterior Fisher in the covariance-copy term. Nor does G2 discard sources that fail G1.

## 2. The full Gaussian tangent, rather than an affine approximation

Gaussian positivity gives the exact Hessian inequality

    D^2 log phi>=-Gamma^(-1).

It follows globally, for the actual two receivers, that

    log[phi(z+Lw)/phi(z)]>= g.w-b_w/2,
    log[phi(z-Lw)/phi(z)]>=-g.w-b_w/2,
    b_w=(Lw)^T Gamma^(-1)(Lw)<=kappa^2|w|^2.        (G3)

Thus fast variation of the posterior covariance along a mark is harmless for this particular lower comparison. G3 is not a Taylor approximation which would require curvature to stay nearly constant out to |w|~1/|g|.

Write ell=-log u, M=exp(ell), h=(k-1)ell. By SCW2--4, the one-sided constrained scalar psi_(k,M) is increasing in its argument and is M-Lipschitz in its logarithm. Therefore the true paired bracket, after dropping only its nonnegative reserve, is at least

    F_(k,ell)(|g.w|)-M b_w.                        (G4)

For h<=1/96, SCW8 implies on every mark

    bracket >=(1/2)S_k(|g.w|)
          -2(g.w)^2 1_(|g.w|<=48h)-M b_w,          (G5)

where

    S_k(s)=(k-1)[1-exp(-s/(k-1))]+exp(-s)-1,
    S_k(s)>=(1/12)min(s^2,1),       k>=4.           (G6)

We use G5 only for |w|<=1/kappa. For the complementary marks the direct scalar floor is better: since s>=0 and 0<=r<=M,

    s r^k-1-k(r-1)>=-1-k(M-1).

The same small-headroom range gives k(M-1)<=2h. Hence the full paired bracket, including the reserve, is at least

                         -2-4h>=-3                (G7)

on ALL outer marks. This bound is independent of k. There is no outer-tail deletion and no use of the nonintegrable quadratic Gaussian correction there.

## 3. Exact projected stable integrals

Let

    c_(d,sigma)=int_(R^(d-1))(1+|y|^2)^(-(d+sigma)/2)dy,

with c_(1,sigma)=1. Rotation and integration in the transverse variables give

    int min((g.w)^2,1)nu(dw)=A_(d,sigma)|g|^sigma,
    A_(d,sigma)=2c_(d,sigma)[1/(2-sigma)+1/sigma],

    int (g.w)^2 1_(|g.w|<=s)nu(dw)
        =B_(d,sigma)s^(2-sigma)|g|^sigma,
    B_(d,sigma)=2c_(d,sigma)/(2-sigma).             (G8)

Both formulas are interpreted as zero when g=0. These are full-space identities, so the thin slab in the second line causes no unaccounted transverse contribution.

The remaining Gaussian and outer-tail integrals are

    int_(|w|<=1/kappa) b_w nu(dw)
                <=|S^(d-1)| kappa^sigma/(2-sigma),
    int_(|w|>1/kappa)nu(dw)
                =|S^(d-1)| kappa^sigma/sigma.       (G9)

The zero-map case kappa=0 is trivial. Otherwise all these statements are finite ordinary integrals.

## 4. Proof of the pointwise current estimate

Insert G5 into the actual factor `(u^k phi/2)q`, retaining a for its nonnegative term and b for its negative terms. By G6--9, its inner-mark part is bounded below by u^k phi times

    [a A_(d,sigma)/48
       -b B_(d,sigma)48^(2-sigma)h^(2-sigma)]|g|^sigma
                                        -C_(d,sigma,a,b)kappa^sigma.  (G10)

Here the positive full-space min-integral was reduced to the inner ball by subtracting at most its outer tail rate. The Gaussian error uses M<=exp(1/[96(k-1)])<2. All constants are uniform for k>=4.

The outer marks contribute at worst another structural multiple of `-u^k phi kappa^sigma` by G7 and the full upper row. Choose

    h_*<=min(1/96,
       [a A_(d,sigma)/(96b B_(d,sigma)48^(2-sigma))]^(1/(2-sigma))).

Then the coefficient of |g|^sigma in G10 is at least a A_(d,sigma)/96. This proves G2. The argument needs only the exact Gaussian tangent and the true upper receiver bound, so it applies to the actual FPC backprojection even when its local score varies rapidly.

## 5. Exact affine-log calibration and order dependence

For an exactly reciprocal affine-log test, one can integrate the entire saturated scalar explicitly. This formula was independently derived by `/root/original_communication` during the present check. Write n=k-1. Integration by parts and

    exp(-s/n)-exp(-s)=int_(1/n)^1 s exp(-ts)dt

give the absolutely convergent identity

    int_0^infinity S_k(s)s^(-1-sigma)ds
       =[Gamma(2-sigma)/sigma] int_(1/n)^1 t^(sigma-2)dt.         (G11)

It equals `Gamma(1-sigma)(n^(1-sigma)-1)/sigma` when sigma!=1 and log n when sigma=1. Multiplication by `2c_(d,sigma)|g|^sigma` gives its d-dimensional projected integral. The coefficient stays bounded above as k grows when sigma>1, grows logarithmically at sigma=1, and grows like k^(1-sigma) when sigma<1. Its positive lower bound for k>=4 is uniform.

G11 is a calibration, not a replacement of the true phi by an affine profile. The rigorous bound G2 used G3--10 and holds at every stable order. It deliberately does not import the large-k gain in G11 into a true-source theorem with an unpaid outer-mark error.

## 6. Exact remaining interfaces

On near-saturated sources, integrating the negative clock term in G2 against the actual base uses `int u_i^k phi_i dmu=pE`; restricting to a subset only decreases this nonnegative integral. Its cost is therefore at most C p kappa^sigma E. The positive term is the actual weighted SOURCE score

    int u_i^k phi_i |L^T grad log phi_i|^sigma dmu.

An ordinary conditional Jensen inequality gives an UPPER bound for such a source score in terms of output information; it does not automatically provide the lower bound needed to pay the full covariance-copy Fisher. That transfer must be proved with its direction intact.

The sources with `(k-1)log(1/u_i)>h_*` remain in the full FPC current. A static Euler-weighted small-headroom estimate does not by itself integrate their adverse contribution over all observation ages. PGC's complete original source and its actual material-action ledger remain available for that task. The present theorem resolves the earlier concern that changing Gaussian curvature might invalidate the pointwise fractional-score lower bound. It does not resolve either of these two further obligations or the target theorem.
