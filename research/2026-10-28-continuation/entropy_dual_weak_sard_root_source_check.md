# Root primary-source check for EWS

Date: 2026-10-28. Reviewer: /root.
Reviewed complete EWS source e810b741b1c82de684fdd9c3f306c914c06f399e,
its independent audit f00817bdfa5425ca9dd9e510802052904ea0ef91, and the
following primary inputs directly through their PDFs.

Liu–Maly, A strictly convex Sobolev function with null Hessian minors,
Theorem1 (PDF page4):
https://www2.karlin.mff.cuni.cz/kma-preprints/2015-pap/2015-499.pdf
The stated theorem permits simultaneously dimension2, rank at most1,
W2,3/2, and a gradient Holder exponent3/4, with a strictly convex C1
potential and gradient homeomorphism. These are exactly EWS's inputs;
no borderline W2,2 regularity is inferred.

Alberti–Bianchini–Crippa, Structure of level sets and Sard-type
properties of Lipschitz maps, introduction and Section4:
https://cvgmt.sns.it/media/doc/paper/1475/abc-LipSard-final.pdf
The weaker critical pushforward convention restricts to positive-length
connected level components. EWS5 explicitly pays this restriction by
images of nondegenerate physical horizontal intervals. Merely showing
a nonzero critical pushforward without that refinement would not have
checked this convention.

Root reconstruction: Holder control of grad U gives the local
Monge–Ampere growth bound Cr^(3/2); hence its restriction has finite
1-energy. The polar Fourier identity yields L2 spatial projections in
almost every direction. Angular Fubini simultaneously pays the chosen
inverse-gap moment q=1/2. The two Lipschitz area formulas for P and
(P1,eta), with their almost-everywhere injectivity on the collapsed
piece, identify that projected measure with F's critical-area
pushforward. It is nonzero, and its density is L2. The full Airy
compatibility is retained; the actual finite positive hinge source is
not. No gap found in this scoped geometric countertest.
